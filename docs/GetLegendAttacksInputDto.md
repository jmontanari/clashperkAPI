# GetLegendAttacksInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tags** | **List[str]** |  | 

## Example

```python
from clashperkapi.models.get_legend_attacks_input_dto import GetLegendAttacksInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetLegendAttacksInputDto from a JSON string
get_legend_attacks_input_dto_instance = GetLegendAttacksInputDto.from_json(json)
# print the JSON string representation of the object
print(GetLegendAttacksInputDto.to_json())

# convert the object into a dict
get_legend_attacks_input_dto_dict = get_legend_attacks_input_dto_instance.to_dict()
# create an instance of GetLegendAttacksInputDto from a dict
get_legend_attacks_input_dto_from_dict = GetLegendAttacksInputDto.from_dict(get_legend_attacks_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


