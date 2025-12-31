# LegendAttackLogDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **float** |  | 
**start** | **float** |  | 
**end** | **float** |  | 
**diff** | **float** |  | 
**type** | **str** |  | 

## Example

```python
from clashperkapi.models.legend_attack_log_dto import LegendAttackLogDto

# TODO update the JSON string below
json = "{}"
# create an instance of LegendAttackLogDto from a JSON string
legend_attack_log_dto_instance = LegendAttackLogDto.from_json(json)
# print the JSON string representation of the object
print(LegendAttackLogDto.to_json())

# convert the object into a dict
legend_attack_log_dto_dict = legend_attack_log_dto_instance.to_dict()
# create an instance of LegendAttackLogDto from a dict
legend_attack_log_dto_from_dict = LegendAttackLogDto.from_dict(legend_attack_log_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


