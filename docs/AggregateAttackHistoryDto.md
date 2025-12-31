# AggregateAttackHistoryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**season** | **str** |  | 
**total_wars** | **float** |  | 
**total_attacks** | **float** |  | 
**total3_stars** | **float** |  | 
**total_missed** | **float** |  | 
**total_stars** | **float** |  | 

## Example

```python
from clashperkapi.models.aggregate_attack_history_dto import AggregateAttackHistoryDto

# TODO update the JSON string below
json = "{}"
# create an instance of AggregateAttackHistoryDto from a JSON string
aggregate_attack_history_dto_instance = AggregateAttackHistoryDto.from_json(json)
# print the JSON string representation of the object
print(AggregateAttackHistoryDto.to_json())

# convert the object into a dict
aggregate_attack_history_dto_dict = aggregate_attack_history_dto_instance.to_dict()
# create an instance of AggregateAttackHistoryDto from a dict
aggregate_attack_history_dto_from_dict = AggregateAttackHistoryDto.from_dict(aggregate_attack_history_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


