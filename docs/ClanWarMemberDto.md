# ClanWarMemberDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attacks** | [**List[ClanWarAttackDto]**](ClanWarAttackDto.md) |  | [optional] 
**best_opponent_attack** | [**ClanWarAttackDto**](ClanWarAttackDto.md) |  | [optional] 
**map_position** | **float** |  | 
**name** | **str** |  | 
**opponent_attacks** | **float** |  | 
**tag** | **str** |  | 
**townhall_level** | **float** |  | 

## Example

```python
from clashperkapi.models.clan_war_member_dto import ClanWarMemberDto

# TODO update the JSON string below
json = "{}"
# create an instance of ClanWarMemberDto from a JSON string
clan_war_member_dto_instance = ClanWarMemberDto.from_json(json)
# print the JSON string representation of the object
print(ClanWarMemberDto.to_json())

# convert the object into a dict
clan_war_member_dto_dict = clan_war_member_dto_instance.to_dict()
# create an instance of ClanWarMemberDto from a dict
clan_war_member_dto_from_dict = ClanWarMemberDto.from_dict(clan_war_member_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


