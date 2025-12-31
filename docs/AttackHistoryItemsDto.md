# AttackHistoryItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[AttackHistoryDto]**](AttackHistoryDto.md) |  | 

## Example

```python
from clashperkapi.models.attack_history_items_dto import AttackHistoryItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of AttackHistoryItemsDto from a JSON string
attack_history_items_dto_instance = AttackHistoryItemsDto.from_json(json)
# print the JSON string representation of the object
print(AttackHistoryItemsDto.to_json())

# convert the object into a dict
attack_history_items_dto_dict = attack_history_items_dto_instance.to_dict()
# create an instance of AttackHistoryItemsDto from a dict
attack_history_items_dto_from_dict = AttackHistoryItemsDto.from_dict(attack_history_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


