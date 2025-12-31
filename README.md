# clashperkapi

Python client for the ClashPerk API.

API endpoints are protected by **Cloudflare** with a global rate limit of **300 requests per 10 seconds**. Response **caching is enabled**, with duration varying across different endpoints for optimal performance. API **access is limited** and reviewed individually. If you'd like to request access, reach out to us on Discord.

By using this API, you agree to fair usage. Access may be revoked for abuse, misuse, or security violations.

[Join our Discord](https://discord.gg/ppuppun) | [Terms of Service](https://clashperk.com/terms) | [Privacy Policy](https://clashperk.com/privacy)

## Requirements

- Python 3.8+
- pydantic >= 2
- urllib3 >= 1.25.3

## Installation

```bash
# Install from source
pip install -e .

# Or install dependencies directly
pip install -r requirements.txt
```

## Quick Start

The `ClashPerkClient` wrapper provides a simplified interface to all API endpoints with automatic re-authentication.

```python
from clashperkapi.client import ClashPerkClient

# Create client and login with passKey
client = ClashPerkClient()
client.login(pass_key="your-pass-key")

# Or login with API key (no auto-reauth)
# client.login(api_key="your-api-key")

# Now use any API method
last_seen = client.get_last_seen("#CLANTAG")
print(f"Members: {len(last_seen.items)}")
```

## Authentication

The API supports two authentication methods:

### PassKey Authentication (Recommended)
- Tokens expire after 2 hours
- Client automatically re-authenticates when token expires
- Use `client.login(pass_key="...")`

### API Key Authentication
- No expiration
- No auto-reauth (key is static)
- Use `client.login(api_key="...")`

## Client Methods

### Players API

```python
from datetime import datetime, timedelta

# Get player's clan history
history = client.get_clan_history("#PLAYERTAG")
for entry in history.items:
    print(f"{entry.clan_name}: {entry.joined_at}")

# Get attack history (wars)
start = datetime.now() - timedelta(days=30)
attacks = client.get_attack_history("#PLAYERTAG", start_date=start)

# Get aggregated war stats
stats = client.aggregate_attack_history("#PLAYERTAG", start_date=start)
```

### Clans API

```python
# Get last seen data for all clan members
last_seen = client.get_last_seen("#CLANTAG")
for member in last_seen.items:
    print(f"{member.name}: last seen {member.last_seen}")
```

### Legends API

```python
# Get legend ranking thresholds
thresholds = client.get_legend_ranking_thresholds()

# Get legend attacks for a player
attacks = client.get_legend_attacks("#PLAYERTAG")

# Get leaderboard for multiple players
leaderboard = client.get_legend_leaderboard(
    player_tags=["#TAG1", "#TAG2"],
    min_rank=1,
    max_rank=1000
)
```

### Guilds API

```python
# Get clans linked to a Discord guild
clans = client.get_guild_clans("123456789012345678")
```

### Wars API

```python
# Get CWL groups for a clan
cwl = client.get_clan_war_league_groups("#CLANTAG")

# Get specific war details
war = client.get_clan_war("#CLANTAG", war_id="warId123")
```

### Links API

> **Note:** Requires `fetch:links` or `manage:links` role.

```python
# Get links by player tags
links = client.get_links_by_player_tags(["#TAG1", "#TAG2"])

# Get links by Discord user IDs
links = client.get_links_by_user_ids(["123456789", "987654321"])

# Create a link
client.create_link(player_tag="#PLAYERTAG", user_id="123456789")

# Delete a link
client.delete_link(player_tag="#PLAYERTAG")
```

## Error Handling

```python
from clashperkapi.exceptions import ApiException, UnauthorizedException

try:
    result = client.get_last_seen("#CLANTAG")
except UnauthorizedException:
    print("Authentication failed - check your credentials")
except ApiException as e:
    print(f"API error {e.status}: {e.reason}")
```

## Token Management

```python
# Check if authenticated
if client.is_authenticated():
    print("Client is ready")

# Manually refresh token (passKey auth only)
client.refresh_token()

# Access the underlying API client for advanced usage
api_client = client.get_api_client()
```

## Running Tests

```bash
# Copy env template and fill in credentials
cp .env.example .env

# Run tests
pytest tests/test_client.py -v
```

## Regenerating the SDK

If the API spec changes, regenerate the SDK:

```bash
cd generator
python download_spec.py  # Download latest spec
python generator.py       # Regenerate SDK
```

Note: The `client/` directory and `README.md` are preserved (see `.openapi-generator-ignore`).

## Documentation For API Endpoints

All URIs are relative to `https://api.clashperk.com/v1`

| Class | Method | Description |
|-------|--------|-------------|
| AuthApi | [login](docs/AuthApi.md#login) | Authenticate with passKey |
| ClansApi | [get_last_seen](docs/ClansApi.md#get_last_seen) | Get last seen for clan members |
| GuildsApi | [get_guild_clans](docs/GuildsApi.md#get_guild_clans) | Get clans for a guild |
| LegendsApi | [get_legend_ranking_thresholds](docs/LegendsApi.md#get_legend_ranking_thresholds) | Get legend thresholds |
| LegendsApi | [get_legend_attacks](docs/LegendsApi.md#get_legend_attacks) | Get legend attacks |
| LinksApi | [get_links](docs/LinksApi.md#get_links) | Get links by tags/IDs |
| PlayersApi | [get_clan_history](docs/PlayersApi.md#get_clan_history) | Get player clan history |
| PlayersApi | [get_attack_history](docs/PlayersApi.md#get_attack_history) | Get player war history |
| WarsApi | [get_clan_war_league_groups](docs/WarsApi.md#get_clan_war_league_groups) | Get CWL groups |

See [docs/](docs/) for complete API documentation.

## Disclaimer

This project is an **unofficial** Python client for the ClashPerk API. It is not developed, maintained, or endorsed by ClashPerk or its team.

- **ClashPerk** is a third-party service for Clash of Clans Discord bots
- **Clash of Clans** is a trademark of Supercell Oy
- This client is provided "as is" without warranty of any kind

For official ClashPerk support, visit [discord.gg/ppuppun](https://discord.gg/ppuppun).

## License

This client library is licensed under the [MIT License](LICENSE) - free to use, modify, and distribute.

**Note:** This license covers only the client library code. Use of the ClashPerk API itself is subject to [ClashPerk's Terms of Service](https://clashperk.com/terms) and requires separate authorization from the ClashPerk team.
