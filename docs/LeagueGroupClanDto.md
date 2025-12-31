# LeagueGroupClanDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**league_id** | **float** |  | 

## Example

```python
from clashperkapi.models.league_group_clan_dto import LeagueGroupClanDto

# TODO update the JSON string below
json = "{}"
# create an instance of LeagueGroupClanDto from a JSON string
league_group_clan_dto_instance = LeagueGroupClanDto.from_json(json)
# print the JSON string representation of the object
print(LeagueGroupClanDto.to_json())

# convert the object into a dict
league_group_clan_dto_dict = league_group_clan_dto_instance.to_dict()
# create an instance of LeagueGroupClanDto from a dict
league_group_clan_dto_from_dict = LeagueGroupClanDto.from_dict(league_group_clan_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


