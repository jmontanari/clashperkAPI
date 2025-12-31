# ClanWarLeaguesDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**season** | **str** |  | 
**rounds** | [**List[ClanWarLeagueRound]**](ClanWarLeagueRound.md) |  | 
**clans** | [**List[LeagueGroupClanDto]**](LeagueGroupClanDto.md) |  | 
**wars** | [**List[ClanWarDto]**](ClanWarDto.md) |  | 

## Example

```python
from clashperkapi.models.clan_war_leagues_dto import ClanWarLeaguesDto

# TODO update the JSON string below
json = "{}"
# create an instance of ClanWarLeaguesDto from a JSON string
clan_war_leagues_dto_instance = ClanWarLeaguesDto.from_json(json)
# print the JSON string representation of the object
print(ClanWarLeaguesDto.to_json())

# convert the object into a dict
clan_war_leagues_dto_dict = clan_war_leagues_dto_instance.to_dict()
# create an instance of ClanWarLeaguesDto from a dict
clan_war_leagues_dto_from_dict = ClanWarLeaguesDto.from_dict(clan_war_leagues_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


