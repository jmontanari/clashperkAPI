# AttackHistoryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**war_type** | [**WarTypes**](WarTypes.md) |  | 
**start_time** | **datetime** |  | 
**end_time** | **datetime** |  | 
**attacks** | [**List[AttackRecordDto]**](AttackRecordDto.md) |  | 
**season** | **str** |  | 
**id** | **float** |  | 
**clan** | [**AttackHistoryDtoClan**](AttackHistoryDtoClan.md) |  | 
**opponent** | [**AttackHistoryDtoClan**](AttackHistoryDtoClan.md) |  | 
**attacker** | [**AttackHistoryDtoAttacker**](AttackHistoryDtoAttacker.md) |  | 
**attacks_per_member** | **float** |  | 
**team_size** | **float** |  | 

## Example

```python
from clashperkapi.models.attack_history_dto import AttackHistoryDto

# TODO update the JSON string below
json = "{}"
# create an instance of AttackHistoryDto from a JSON string
attack_history_dto_instance = AttackHistoryDto.from_json(json)
# print the JSON string representation of the object
print(AttackHistoryDto.to_json())

# convert the object into a dict
attack_history_dto_dict = attack_history_dto_instance.to_dict()
# create an instance of AttackHistoryDto from a dict
attack_history_dto_from_dict = AttackHistoryDto.from_dict(attack_history_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


