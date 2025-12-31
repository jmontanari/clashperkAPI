"""
Integration tests for ClashPerkClient.

These tests require a valid passKey and test data configured in .env file.
Copy .env.example to .env and fill in your credentials before running.

Run with: pytest tests/test_client.py -v
"""

import os
from datetime import datetime, timedelta

import pytest
from dotenv import load_dotenv

from clashperkapi.client import ClashPerkClient
from clashperkapi.exceptions import ApiException

# Load environment variables from .env file
load_dotenv()


# ==================== FIXTURES ====================


@pytest.fixture(scope="module")
def pass_key() -> str:
    """Get passKey from environment."""
    key = os.getenv("CLASHPERK_PASS_KEY")
    if not key or key == "your-pass-key-here":
        pytest.skip("CLASHPERK_PASS_KEY not configured in .env")
    return key


@pytest.fixture(scope="module")
def player_tag() -> str:
    """Get test player tag from environment."""
    tag = os.getenv("TEST_PLAYER_TAG", "#2Y02VLGGL")
    return tag


@pytest.fixture(scope="module")
def clan_tag() -> str:
    """Get test clan tag from environment."""
    tag = os.getenv("TEST_CLAN_TAG")
    if not tag or tag == "#XYZ789":
        pytest.skip("TEST_CLAN_TAG not configured in .env")
    return tag


@pytest.fixture(scope="module")
def guild_id() -> str:
    """Get test guild ID from environment."""
    gid = os.getenv("TEST_GUILD_ID")
    if not gid or gid == "123456789012345678":
        pytest.skip("TEST_GUILD_ID not configured in .env")
    return gid


@pytest.fixture(scope="module")
def client(pass_key: str) -> ClashPerkClient:
    """Create and authenticate a ClashPerkClient."""
    client = ClashPerkClient()
    response = client.login(pass_key=pass_key)
    assert response is not None
    assert response.access_token is not None
    print(f"\nLogged in successfully. User ID: {response.user_id}")
    return client


# ==================== AUTH TESTS ====================


class TestAuthentication:
    """Test authentication functionality."""

    def test_login_with_pass_key(self, pass_key: str):
        """Test login with passKey returns valid token."""
        client = ClashPerkClient()
        response = client.login(pass_key=pass_key)

        assert response is not None
        assert response.access_token is not None
        assert len(response.access_token) > 0
        assert client.is_authenticated()

    def test_login_requires_credential(self):
        """Test login fails without credentials."""
        client = ClashPerkClient()
        with pytest.raises(ValueError, match="Provide either pass_key or api_key"):
            client.login()

    def test_login_rejects_both_credentials(self):
        """Test login fails with both credentials."""
        client = ClashPerkClient()
        with pytest.raises(ValueError, match="not both"):
            client.login(pass_key="a", api_key="b")

    def test_unauthenticated_client_raises_error(self):
        """Test that API calls fail without authentication."""
        client = ClashPerkClient()
        with pytest.raises(RuntimeError, match="not authenticated"):
            client.get_legend_ranking_thresholds()


# ==================== PLAYERS API TESTS ====================


class TestPlayersApi:
    """Test Players API endpoints."""

    def test_get_clan_history(self, client: ClashPerkClient, player_tag: str):
        """Test getting player's clan history."""
        result = client.get_clan_history(player_tag)

        assert result is not None
        print(f"\nClan history for {player_tag}: {len(result.items or [])} entries")

    def test_get_attack_history(self, client: ClashPerkClient, player_tag: str):
        """Test getting player's attack history."""
        # Get history from last 30 days
        start_date = datetime.now() - timedelta(days=30)
        result = client.get_attack_history(player_tag, start_date)

        assert result is not None
        print(f"\nAttack history for {player_tag}: {len(result.items or [])} wars")

    def test_aggregate_attack_history(self, client: ClashPerkClient, player_tag: str):
        """Test getting aggregated attack stats."""
        start_date = datetime.now() - timedelta(days=90)
        result = client.aggregate_attack_history(player_tag, start_date)

        assert result is not None
        print(f"\nAggregated stats for {player_tag}: {result}")


# ==================== CLANS API TESTS ====================


class TestClansApi:
    """Test Clans API endpoints."""

    def test_get_last_seen(self, client: ClashPerkClient, clan_tag: str):
        """Test getting last seen data for clan members."""
        result = client.get_last_seen(clan_tag)

        assert result is not None
        assert result.items is not None
        print(f"\nLast seen for {clan_tag}: {len(result.items)} members")


# ==================== LEGENDS API TESTS ====================


class TestLegendsApi:
    """Test Legends API endpoints."""

    def test_get_legend_ranking_thresholds(self, client: ClashPerkClient):
        """Test getting legend ranking thresholds."""
        result = client.get_legend_ranking_thresholds()

        assert result is not None
        print(f"\nLegend thresholds: {result}")

    def test_get_legend_attacks(self, client: ClashPerkClient, player_tag: str):
        """Test getting legend attacks for a player."""
        try:
            result = client.get_legend_attacks(player_tag)
            assert result is not None
            print(f"\nLegend attacks for {player_tag}: {result}")
        except ApiException as e:
            if e.status == 404:
                pytest.skip(f"Player {player_tag} has no legend data")
            raise

    def test_get_legend_leaderboard(self, client: ClashPerkClient, player_tag: str):
        """Test getting legend leaderboard for players."""
        result = client.get_legend_leaderboard([player_tag])

        assert result is not None
        print(f"\nLeaderboard for {player_tag}: {result}")


# ==================== GUILDS API TESTS ====================


class TestGuildsApi:
    """Test Guilds API endpoints."""

    def test_get_guild_clans(self, client: ClashPerkClient, guild_id: str):
        """Test getting clans for a guild."""
        try:
            result = client.get_guild_clans(guild_id)
            assert result is not None
            print(f"\nGuild {guild_id} clans: {result}")
        except ApiException as e:
            if e.status in (403, 404):
                pytest.skip(f"Guild {guild_id} access forbidden or not found")
            raise


# ==================== WARS API TESTS ====================


class TestWarsApi:
    """Test Wars API endpoints."""

    def test_get_clan_war_league_groups(self, client: ClashPerkClient, clan_tag: str):
        """Test getting CWL groups for a clan."""
        try:
            result = client.get_clan_war_league_groups(clan_tag)
            assert result is not None
            print(f"\nCWL groups for {clan_tag}: {result}")
        except ApiException as e:
            if e.status == 404:
                pytest.skip(f"No CWL data for {clan_tag}")
            raise


# ==================== LINKS API TESTS ====================
# NOTE: Links API requires 'fetch:links' or 'manage:links' role
# These tests are skipped until access is granted

# class TestLinksApi:
#     """Test Links API endpoints."""
#
#     def test_get_links_by_player(self, client: ClashPerkClient, player_tag: str):
#         """Test getting links by player tag."""
#         result = client.get_links_by_player_tags([player_tag])
#
#         assert result is not None
#         print(f"\nLinks for {player_tag}: {result}")


# ==================== AUTO-REAUTH TEST ====================


class TestAutoReauth:
    """Test auto-reauth functionality."""

    def test_refresh_token(self, client: ClashPerkClient):
        """Test manual token refresh."""
        # Refresh token
        response = client.refresh_token()

        assert response is not None
        assert response.access_token is not None
        print(f"\nToken refreshed successfully. User ID: {response.user_id}")
