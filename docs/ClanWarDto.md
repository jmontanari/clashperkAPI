# ClanWarDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | **str** |  | 
**start_time** | **str** |  | 
**preparation_start_time** | **str** |  | 
**end_time** | **str** |  | 
**battle_modifier** | **str** |  | [optional] 
**attacks_per_member** | **float** |  | [optional] 
**round** | **float** |  | [optional] 
**war_tag** | **str** |  | [optional] 
**team_size** | **float** |  | 
**clan** | [**WarClanDto**](WarClanDto.md) |  | 
**opponent** | [**WarClanDto**](WarClanDto.md) |  | 
**result** | **str** |  | 

## Example

```python
from clashperkapi.models.clan_war_dto import ClanWarDto

# TODO update the JSON string below
json = "{}"
# create an instance of ClanWarDto from a JSON string
clan_war_dto_instance = ClanWarDto.from_json(json)
# print the JSON string representation of the object
print(ClanWarDto.to_json())

# convert the object into a dict
clan_war_dto_dict = clan_war_dto_instance.to_dict()
# create an instance of ClanWarDto from a dict
clan_war_dto_from_dict = ClanWarDto.from_dict(clan_war_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


