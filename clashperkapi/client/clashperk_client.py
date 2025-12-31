"""
ClashPerk API Client wrapper.

Provides a simplified interface to the ClashPerk API with all endpoints
accessible through a single client instance. Includes automatic
re-authentication when tokens expire.
"""

import functools
import logging
from datetime import datetime
from enum import Enum
from typing import Any, Callable, Optional, TypeVar

from clashperkapi.api_client import ApiClient
from clashperkapi.configuration import Configuration
from clashperkapi.exceptions import UnauthorizedException

# API imports
from clashperkapi.api.auth_api import AuthApi
from clashperkapi.api.clans_api import ClansApi
from clashperkapi.api.guilds_api import GuildsApi
from clashperkapi.api.legends_api import LegendsApi
from clashperkapi.api.links_api import LinksApi
from clashperkapi.api.players_api import PlayersApi
from clashperkapi.api.rosters_api import RostersApi
from clashperkapi.api.wars_api import WarsApi

# Model imports for type hints and convenience
from clashperkapi.models.login_input_dto import LoginInputDto
from clashperkapi.models.login_ok_dto import LoginOkDto
from clashperkapi.models.last_seen_dto import LastSeenDto
from clashperkapi.models.clan_history_items_dto import ClanHistoryItemsDto
from clashperkapi.models.attack_history_items_dto import AttackHistoryItemsDto
from clashperkapi.models.aggregate_attack_history_items_dto import (
    AggregateAttackHistoryItemsDto,
)
from clashperkapi.models.links_dto import LinksDto
from clashperkapi.models.get_links_input_dto import GetLinksInputDto
from clashperkapi.models.create_link_input_dto import CreateLinkInputDto
from clashperkapi.models.legend_ranking_thresholds_dto import (
    LegendRankingThresholdsDto,
)
from clashperkapi.models.legend_attacks_dto import LegendAttacksDto
from clashperkapi.models.legend_attacks_items_dto import LegendAttacksItemsDto
from clashperkapi.models.leaderboard_by_tags_items_dto import (
    LeaderboardByTagsItemsDto,
)
from clashperkapi.models.leaderboard_by_tags_input_dto import (
    LeaderboardByTagsInputDto,
)
from clashperkapi.models.get_legend_attacks_input_dto import GetLegendAttacksInputDto
from clashperkapi.models.guild_clans_dto import GuildClansDto
from clashperkapi.models.reorder_clan_categories_input import (
    ReorderClanCategoriesInput,
)
from clashperkapi.models.clan_war_dto import ClanWarDto
from clashperkapi.models.clan_war_leagues_dto import ClanWarLeaguesDto
from clashperkapi.models.rosters_entity import RostersEntity
from clashperkapi.models.get_rosters_dto import GetRostersDto
from clashperkapi.models.transfer_roster_members_dto import TransferRosterMembersDto
from clashperkapi.models.transfer_roster_members_input import TransferRosterMembersInput
from clashperkapi.models.remove_members_bulk_input import RemoveMembersBulkInput


logger = logging.getLogger(__name__)

T = TypeVar("T")


class AuthMethod(Enum):
    """Authentication methods supported by the client."""

    NONE = "none"
    PASS_KEY = "pass_key"
    API_KEY = "api_key"


def auto_reauth(func: Callable[..., T]) -> Callable[..., T]:
    """
    Decorator that automatically re-authenticates on 401 Unauthorized errors.

    Only works for passKey authentication, as tokens and API keys cannot be
    refreshed automatically.
    """

    @functools.wraps(func)
    def wrapper(self: "ClashPerkClient", *args: Any, **kwargs: Any) -> T:
        try:
            return func(self, *args, **kwargs)
        except UnauthorizedException:
            # Only auto-reauth if using passKey authentication
            if self._auth_method == AuthMethod.PASS_KEY and self._pass_key:
                logger.info("Token expired, re-authenticating with passKey...")
                self._do_login(self._pass_key)
                # Retry the original call
                return func(self, *args, **kwargs)
            else:
                # Can't auto-reauth with token or API key
                logger.warning(
                    "Authentication failed. Cannot auto-reauth with %s.",
                    self._auth_method.value,
                )
                raise

    return wrapper


class ClashPerkClient:
    """
    ClashPerk API Client wrapper.

    Provides convenient access to all ClashPerk API endpoints through a single
    client instance. Handles authentication and provides both direct API access
    and simplified wrapper methods.

    Features:
        - Automatic re-authentication when tokens expire (passKey auth)
        - Simplified wrapper methods for all API endpoints
        - Direct API class access for advanced usage

    Usage:
        # PassKey authentication (recommended - supports auto-reauth)
        client = ClashPerkClient()
        client.login(pass_key="your-pass-key")

        # API key authentication (no auto-reauth)
        client = ClashPerkClient()
        client.login(api_key="your-api-key")

        # Make API calls (auto-reauth on expiration for passKey)
        history = client.get_clan_history("#PLAYERTAG")
        last_seen = client.get_last_seen("#CLANTAG")
    """

    def __init__(
        self,
        host: str = "https://api.clashperk.com/v1",
        auto_reauth: bool = True,
    ) -> None:
        """
        Initialize the ClashPerk client.

        Args:
            host: The API host URL. Defaults to https://api.clashperk.com/v1
            auto_reauth: Whether to automatically re-authenticate on 401 errors.
                         Only works with passKey authentication. Defaults to True.
        """
        self.configuration = Configuration(host=host)
        self.client: Optional[ApiClient] = None
        self.auto_reauth_enabled = auto_reauth

        # Authentication state
        self._auth_method = AuthMethod.NONE
        self._pass_key: Optional[str] = None

    # ==================== AUTHENTICATION ====================

    def _do_login(self, pass_key: str) -> LoginOkDto:
        """Internal login method that performs the actual authentication."""
        # Create temporary client for login
        temp_client = ApiClient(self.configuration)
        auth_api = AuthApi(temp_client)

        login_input = LoginInputDto(pass_key=pass_key)
        response = auth_api.login(login_input)

        # Store the token and create authenticated client
        self.configuration.access_token = response.access_token
        self.client = ApiClient(self.configuration)

        return response

    def login(
        self,
        *,
        pass_key: Optional[str] = None,
        api_key: Optional[str] = None,
    ) -> Optional[LoginOkDto]:
        """
        Authenticate with the ClashPerk API.

        Provide exactly one of pass_key or api_key.

        Args:
            pass_key: Your ClashPerk passKey. Tokens expire after 2 hours but
                      will auto-refresh when using this method.
            api_key: Your ClashPerk API key. No expiration, no auto-reauth.

        Returns:
            LoginOkDto with token info (pass_key auth only), None for api_key auth

        Raises:
            ValueError: If neither or both credentials are provided

        Examples:
            # PassKey auth (recommended - supports auto-reauth)
            client.login(pass_key="your-pass-key")

            # API key auth
            client.login(api_key="your-api-key")
        """
        if pass_key and api_key:
            raise ValueError("Provide either pass_key or api_key, not both.")
        if not pass_key and not api_key:
            raise ValueError("Provide either pass_key or api_key.")

        if pass_key:
            # Store credentials for auto-reauth
            self._pass_key = pass_key
            self._auth_method = AuthMethod.PASS_KEY
            return self._do_login(pass_key)
        else:
            # API key auth
            self._auth_method = AuthMethod.API_KEY
            self._pass_key = None
            self.configuration.api_key["x-api-key"] = api_key
            self.client = ApiClient(self.configuration)
            return None

    def refresh_token(self) -> LoginOkDto:
        """
        Manually refresh the access token.

        Only works if you authenticated with a passKey.

        Returns:
            LoginOkDto containing the new access token

        Raises:
            RuntimeError: If not authenticated with passKey
        """
        if self._auth_method != AuthMethod.PASS_KEY or not self._pass_key:
            raise RuntimeError(
                "Cannot refresh token. Only passKey authentication supports refresh. "
                "Please call login() with a passKey first."
            )
        return self._do_login(self._pass_key)

    def is_authenticated(self) -> bool:
        """Check if the client is authenticated."""
        return self.client is not None and self._auth_method != AuthMethod.NONE

    def _ensure_client(self) -> ApiClient:
        """Ensure the client is initialized and authenticated."""
        if self.client is None:
            raise RuntimeError(
                "Client not authenticated. Call login(pass_key=...) or "
                "login(api_key=...) first."
            )
        return self.client

    # ==================== API ACCESSORS ====================

    def get_auth_api(self) -> AuthApi:
        """Get the Auth API instance."""
        return AuthApi(self._ensure_client())

    def get_clans_api(self) -> ClansApi:
        """Get the Clans API instance."""
        return ClansApi(self._ensure_client())

    def get_guilds_api(self) -> GuildsApi:
        """Get the Guilds API instance."""
        return GuildsApi(self._ensure_client())

    def get_legends_api(self) -> LegendsApi:
        """Get the Legends API instance."""
        return LegendsApi(self._ensure_client())

    def get_links_api(self) -> LinksApi:
        """Get the Links API instance."""
        return LinksApi(self._ensure_client())

    def get_players_api(self) -> PlayersApi:
        """Get the Players API instance."""
        return PlayersApi(self._ensure_client())

    def get_rosters_api(self) -> RostersApi:
        """Get the Rosters API instance."""
        return RostersApi(self._ensure_client())

    def get_wars_api(self) -> WarsApi:
        """Get the Wars API instance."""
        return WarsApi(self._ensure_client())

    # ==================== PLAYERS API ====================

    @auto_reauth
    def get_clan_history(self, player_tag: str) -> ClanHistoryItemsDto:
        """
        Get a player's clan membership history.

        Args:
            player_tag: The player's tag (e.g., "#ABC123")

        Returns:
            ClanHistoryItemsDto with the player's clan history
        """
        return PlayersApi(self._ensure_client()).get_clan_history(player_tag)

    @auto_reauth
    def get_attack_history(
        self, player_tag: str, start_date: datetime
    ) -> AttackHistoryItemsDto:
        """
        Get a player's war attack history.

        Args:
            player_tag: The player's tag (e.g., "#ABC123")
            start_date: Start date for the history query

        Returns:
            AttackHistoryItemsDto with the player's attack history
        """
        return PlayersApi(self._ensure_client()).get_attack_history(
            player_tag, start_date
        )

    @auto_reauth
    def aggregate_attack_history(
        self, player_tag: str, start_date: datetime
    ) -> AggregateAttackHistoryItemsDto:
        """
        Get aggregated war attack statistics for a player.

        Args:
            player_tag: The player's tag (e.g., "#ABC123")
            start_date: Start date for aggregation

        Returns:
            AggregateAttackHistoryItemsDto with aggregated stats
        """
        return PlayersApi(self._ensure_client()).aggregate_attack_history(
            player_tag, start_date
        )

    @auto_reauth
    def aggregate_clan_war_league_history(
        self, player_tag: str, start_date: datetime
    ) -> list[object]:
        """
        Get aggregated CWL statistics for a player.

        Args:
            player_tag: The player's tag (e.g., "#ABC123")
            start_date: Start date for aggregation

        Returns:
            List of aggregated CWL stats
        """
        return PlayersApi(self._ensure_client()).aggregate_clan_war_league_history(
            player_tag, start_date
        )

    @auto_reauth
    def add_player_account(self, player_tag: str) -> None:
        """
        Add a player account to be tracked (admin endpoint).

        Args:
            player_tag: The player's tag (e.g., "#ABC123")
        """
        PlayersApi(self._ensure_client()).add_player_account(player_tag)

    # ==================== CLANS API ====================

    @auto_reauth
    def get_last_seen(self, clan_tag: str) -> LastSeenDto:
        """
        Get last seen data for clan members.

        Args:
            clan_tag: The clan's tag (e.g., "#ABC123")

        Returns:
            LastSeenDto with member activity data
        """
        return ClansApi(self._ensure_client()).get_last_seen(clan_tag)

    # ==================== LINKS API ====================
    # NOTE: Requires 'fetch:links' or 'manage:links' role
    # Uncomment when you have access to links endpoints

    # @auto_reauth
    # def get_links_by_player_tags(self, player_tags: list[str]) -> list[LinksDto]:
    #     """
    #     Get player-to-user links by player tags.
    #
    #     Args:
    #         player_tags: List of player tags to query (max 100)
    #
    #     Returns:
    #         List of LinksDto with link information
    #     """
    #     dto = GetLinksInputDto(player_tags=player_tags)
    #     return LinksApi(self._ensure_client()).get_links(dto)

    # @auto_reauth
    # def get_links_by_user_ids(self, user_ids: list[str]) -> list[LinksDto]:
    #     """
    #     Get player-to-user links by Discord user IDs.
    #
    #     Args:
    #         user_ids: List of Discord user IDs to query (max 100)
    #
    #     Returns:
    #         List of LinksDto with link information
    #     """
    #     dto = GetLinksInputDto(user_ids=user_ids)
    #     return LinksApi(self._ensure_client()).get_links(dto)

    # @auto_reauth
    # def create_link(self, player_tag: str, user_id: str) -> None:
    #     """
    #     Create a link between a player and a Discord user.
    #
    #     Args:
    #         player_tag: The player's tag (e.g., "#ABC123")
    #         user_id: The Discord user ID
    #     """
    #     input_dto = CreateLinkInputDto(player_tag=player_tag, user_id=user_id)
    #     LinksApi(self._ensure_client()).link(input_dto)

    # @auto_reauth
    # def delete_link(self, player_tag: str) -> None:
    #     """
    #     Remove a player-to-user link.
    #
    #     Args:
    #         player_tag: The player's tag (e.g., "#ABC123")
    #     """
    #     LinksApi(self._ensure_client()).unlink(player_tag)

    # ==================== LEGENDS API ====================

    @auto_reauth
    def get_legend_ranking_thresholds(self) -> LegendRankingThresholdsDto:
        """
        Get Legend League ranking trophy thresholds.

        Returns:
            LegendRankingThresholdsDto with threshold data
        """
        return LegendsApi(self._ensure_client()).get_legend_ranking_thresholds()

    @auto_reauth
    def get_legend_attacks(self, player_tag: str) -> LegendAttacksDto:
        """
        Get Legend League attack log for a player.

        Args:
            player_tag: The player's tag (e.g., "#ABC123")

        Returns:
            LegendAttacksDto with attack history
        """
        return LegendsApi(self._ensure_client()).get_legend_attacks_by_player_tag(
            player_tag
        )

    @auto_reauth
    def get_legend_attacks_batch(self, player_tags: list[str]) -> LegendAttacksItemsDto:
        """
        Get Legend League attack logs for multiple players.

        Args:
            player_tags: List of player tags to query

        Returns:
            LegendAttacksItemsDto with attack histories
        """
        input_dto = GetLegendAttacksInputDto(player_tags=player_tags)
        return LegendsApi(self._ensure_client()).get_legend_attacks(input_dto)

    @auto_reauth
    def get_legend_leaderboard(
        self,
        player_tags: list[str],
        min_rank: int = 1,
        max_rank: int = 50000,
    ) -> LeaderboardByTagsItemsDto:
        """
        Get Legend League leaderboard data for specific players.

        Args:
            player_tags: List of player tags to query
            min_rank: Minimum rank to include (default: 1)
            max_rank: Maximum rank to include (default: 50000)

        Returns:
            LeaderboardByTagsItemsDto with leaderboard data
        """
        input_dto = LeaderboardByTagsInputDto(
            player_tags=player_tags,
            min_rank=min_rank,
            max_rank=max_rank,
        )
        return LegendsApi(self._ensure_client()).get_leaderboard(input_dto)

    # ==================== GUILDS API ====================

    @auto_reauth
    def get_guild_clans(self, guild_id: str) -> GuildClansDto:
        """
        Get clans tracked by a Discord guild/server.

        Args:
            guild_id: The Discord guild/server ID

        Returns:
            GuildClansDto with clan information
        """
        return GuildsApi(self._ensure_client()).get_guild_clans(guild_id)

    @auto_reauth
    def list_guild_members(
        self, guild_id: str, query: Optional[str] = None
    ) -> list[Any]:
        """
        Search/list members in a Discord guild.

        Args:
            guild_id: The Discord guild/server ID
            query: Optional search query

        Returns:
            List of guild members
        """
        return GuildsApi(self._ensure_client()).list_members(guild_id, query=query)

    @auto_reauth
    def reorder_guild_clans(
        self, guild_id: str, reorder_input: ReorderClanCategoriesInput
    ) -> None:
        """
        Reorder clans in a Discord guild.

        Args:
            guild_id: The Discord guild/server ID
            reorder_input: The reorder configuration
        """
        GuildsApi(self._ensure_client()).reorder_guild_clans(guild_id, reorder_input)

    # ==================== WARS API ====================

    @auto_reauth
    def get_clan_war(self, clan_tag: str, war_id: str) -> ClanWarDto:
        """
        Get details for a specific clan war.

        Args:
            clan_tag: The clan's tag (e.g., "#ABC123")
            war_id: The war identifier

        Returns:
            ClanWarDto with war details
        """
        return WarsApi(self._ensure_client()).get_clan_war(clan_tag, war_id)

    @auto_reauth
    def get_clan_war_league_groups(self, clan_tag: str) -> Any:
        """
        Get CWL group information for a clan.

        Args:
            clan_tag: The clan's tag (e.g., "#ABC123")

        Returns:
            CWL group data
        """
        return WarsApi(self._ensure_client()).get_clan_war_league_groups(clan_tag)

    @auto_reauth
    def get_clan_war_league_for_clan(self, clan_tag: str) -> ClanWarLeaguesDto:
        """
        Get CWL information for a specific clan.

        Args:
            clan_tag: The clan's tag (e.g., "#ABC123")

        Returns:
            ClanWarLeaguesDto with CWL data
        """
        return WarsApi(self._ensure_client()).get_clan_war_league_for_clan(clan_tag)

    # ==================== ROSTERS API ====================

    @auto_reauth
    def get_rosters(self, guild_id: str) -> GetRostersDto:
        """
        Get all rosters for a Discord guild.

        Args:
            guild_id: The Discord guild/server ID

        Returns:
            GetRostersDto with roster list
        """
        return RostersApi(self._ensure_client()).get_rosters(guild_id)

    @auto_reauth
    def get_roster(self, guild_id: str, roster_id: str) -> RostersEntity:
        """
        Get a specific roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier

        Returns:
            RostersEntity with roster details
        """
        return RostersApi(self._ensure_client()).get_roster(guild_id, roster_id)

    @auto_reauth
    def create_roster(self, guild_id: str, body: Optional[dict] = None) -> Any:
        """
        Create a new roster.

        Args:
            guild_id: The Discord guild/server ID
            body: Optional roster configuration

        Returns:
            Created roster data
        """
        return RostersApi(self._ensure_client()).create_roster(guild_id, body=body)

    @auto_reauth
    def delete_roster(self, guild_id: str, roster_id: str) -> None:
        """
        Delete a roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier
        """
        RostersApi(self._ensure_client()).delete_roster(guild_id, roster_id)

    @auto_reauth
    def clone_roster(self, guild_id: str, roster_id: str) -> Any:
        """
        Clone an existing roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier to clone

        Returns:
            Cloned roster data
        """
        return RostersApi(self._ensure_client()).clone_roster(guild_id, roster_id)

    @auto_reauth
    def update_roster(
        self, guild_id: str, roster_id: str, body: Optional[dict] = None
    ) -> Any:
        """
        Update roster settings.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier
            body: Roster update configuration

        Returns:
            Updated roster data
        """
        return RostersApi(self._ensure_client()).update_roster(
            guild_id, roster_id, body=body
        )

    @auto_reauth
    def add_roster_members(self, guild_id: str, roster_id: str) -> None:
        """
        Add members to a roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier
        """
        RostersApi(self._ensure_client()).add_roster_members(roster_id)

    @auto_reauth
    def delete_roster_members(
        self,
        guild_id: str,
        roster_id: str,
        remove_input: RemoveMembersBulkInput,
    ) -> None:
        """
        Remove members from a roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier
            remove_input: Members to remove
        """
        RostersApi(self._ensure_client()).delete_roster_members(
            guild_id, roster_id, remove_input
        )

    @auto_reauth
    def transfer_roster_members(
        self,
        guild_id: str,
        roster_id: str,
        transfer_input: TransferRosterMembersInput,
    ) -> TransferRosterMembersDto:
        """
        Transfer members between rosters.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The source roster identifier
            transfer_input: Transfer configuration

        Returns:
            TransferRosterMembersDto with transfer results
        """
        return RostersApi(self._ensure_client()).transfer_roster_members(
            guild_id, roster_id, transfer_input
        )

    @auto_reauth
    def refresh_roster_members(self, guild_id: str, roster_id: str) -> None:
        """
        Refresh member data in a roster.

        Args:
            guild_id: The Discord guild/server ID
            roster_id: The roster identifier
        """
        RostersApi(self._ensure_client()).refresh_roster_members(guild_id, roster_id)
