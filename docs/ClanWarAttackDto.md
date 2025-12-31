# ClanWarAttackDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attacker_tag** | **str** |  | 
**defender_tag** | **str** |  | 
**stars** | **float** |  | 
**destruction_percentage** | **float** |  | 
**order** | **float** |  | 
**duration** | **float** |  | 

## Example

```python
from clashperkapi.models.clan_war_attack_dto import ClanWarAttackDto

# TODO update the JSON string below
json = "{}"
# create an instance of ClanWarAttackDto from a JSON string
clan_war_attack_dto_instance = ClanWarAttackDto.from_json(json)
# print the JSON string representation of the object
print(ClanWarAttackDto.to_json())

# convert the object into a dict
clan_war_attack_dto_dict = clan_war_attack_dto_instance.to_dict()
# create an instance of ClanWarAttackDto from a dict
clan_war_attack_dto_from_dict = ClanWarAttackDto.from_dict(clan_war_attack_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


