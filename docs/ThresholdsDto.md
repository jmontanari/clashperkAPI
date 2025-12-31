# ThresholdsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rank** | **float** |  | 
**min_trophies** | **float** |  | 

## Example

```python
from clashperkapi.models.thresholds_dto import ThresholdsDto

# TODO update the JSON string below
json = "{}"
# create an instance of ThresholdsDto from a JSON string
thresholds_dto_instance = ThresholdsDto.from_json(json)
# print the JSON string representation of the object
print(ThresholdsDto.to_json())

# convert the object into a dict
thresholds_dto_dict = thresholds_dto_instance.to_dict()
# create an instance of ThresholdsDto from a dict
thresholds_dto_from_dict = ThresholdsDto.from_dict(thresholds_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


