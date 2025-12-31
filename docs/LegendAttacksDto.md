# LegendAttacksDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**season_id** | **str** |  | 
**trophies** | **float** |  | 
**logs** | [**List[LegendAttackLogDto]**](LegendAttackLogDto.md) |  | 

## Example

```python
from clashperkapi.models.legend_attacks_dto import LegendAttacksDto

# TODO update the JSON string below
json = "{}"
# create an instance of LegendAttacksDto from a JSON string
legend_attacks_dto_instance = LegendAttacksDto.from_json(json)
# print the JSON string representation of the object
print(LegendAttacksDto.to_json())

# convert the object into a dict
legend_attacks_dto_dict = legend_attacks_dto_instance.to_dict()
# create an instance of LegendAttacksDto from a dict
legend_attacks_dto_from_dict = LegendAttacksDto.from_dict(legend_attacks_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


