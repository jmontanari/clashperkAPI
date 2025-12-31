# AttackHistoryDtoAttacker


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**tag** | **str** |  | 
**town_hall_level** | **float** |  | 
**map_position** | **float** |  | 

## Example

```python
from clashperkapi.models.attack_history_dto_attacker import AttackHistoryDtoAttacker

# TODO update the JSON string below
json = "{}"
# create an instance of AttackHistoryDtoAttacker from a JSON string
attack_history_dto_attacker_instance = AttackHistoryDtoAttacker.from_json(json)
# print the JSON string representation of the object
print(AttackHistoryDtoAttacker.to_json())

# convert the object into a dict
attack_history_dto_attacker_dict = attack_history_dto_attacker_instance.to_dict()
# create an instance of AttackHistoryDtoAttacker from a dict
attack_history_dto_attacker_from_dict = AttackHistoryDtoAttacker.from_dict(attack_history_dto_attacker_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


