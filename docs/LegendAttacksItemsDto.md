# LegendAttacksItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[LegendAttacksDto]**](LegendAttacksDto.md) |  | 

## Example

```python
from clashperkapi.models.legend_attacks_items_dto import LegendAttacksItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of LegendAttacksItemsDto from a JSON string
legend_attacks_items_dto_instance = LegendAttacksItemsDto.from_json(json)
# print the JSON string representation of the object
print(LegendAttacksItemsDto.to_json())

# convert the object into a dict
legend_attacks_items_dto_dict = legend_attacks_items_dto_instance.to_dict()
# create an instance of LegendAttacksItemsDto from a dict
legend_attacks_items_dto_from_dict = LegendAttacksItemsDto.from_dict(legend_attacks_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


