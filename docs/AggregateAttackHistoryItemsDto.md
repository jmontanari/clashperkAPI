# AggregateAttackHistoryItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[AggregateAttackHistoryDto]**](AggregateAttackHistoryDto.md) |  | 

## Example

```python
from clashperkapi.models.aggregate_attack_history_items_dto import AggregateAttackHistoryItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of AggregateAttackHistoryItemsDto from a JSON string
aggregate_attack_history_items_dto_instance = AggregateAttackHistoryItemsDto.from_json(json)
# print the JSON string representation of the object
print(AggregateAttackHistoryItemsDto.to_json())

# convert the object into a dict
aggregate_attack_history_items_dto_dict = aggregate_attack_history_items_dto_instance.to_dict()
# create an instance of AggregateAttackHistoryItemsDto from a dict
aggregate_attack_history_items_dto_from_dict = AggregateAttackHistoryItemsDto.from_dict(aggregate_attack_history_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


