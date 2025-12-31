# WarClanDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**badge_urls** | [**ClanBadge**](ClanBadge.md) |  | 
**clan_level** | **float** |  | 
**attacks** | **float** |  | 
**stars** | **float** |  | 
**destruction_percentage** | **float** |  | 
**members** | [**List[ClanWarMemberDto]**](ClanWarMemberDto.md) |  | 

## Example

```python
from clashperkapi.models.war_clan_dto import WarClanDto

# TODO update the JSON string below
json = "{}"
# create an instance of WarClanDto from a JSON string
war_clan_dto_instance = WarClanDto.from_json(json)
# print the JSON string representation of the object
print(WarClanDto.to_json())

# convert the object into a dict
war_clan_dto_dict = war_clan_dto_instance.to_dict()
# create an instance of WarClanDto from a dict
war_clan_dto_from_dict = WarClanDto.from_dict(war_clan_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


