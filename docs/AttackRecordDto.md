# AttackRecordDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**defender** | [**AttackRecordDtoDefender**](AttackRecordDtoDefender.md) |  | 
**stars** | **float** |  | 
**true_stars** | **float** |  | 
**defender_tag** | **str** |  | 
**destruction** | **float** |  | 

## Example

```python
from clashperkapi.models.attack_record_dto import AttackRecordDto

# TODO update the JSON string below
json = "{}"
# create an instance of AttackRecordDto from a JSON string
attack_record_dto_instance = AttackRecordDto.from_json(json)
# print the JSON string representation of the object
print(AttackRecordDto.to_json())

# convert the object into a dict
attack_record_dto_dict = attack_record_dto_instance.to_dict()
# create an instance of AttackRecordDto from a dict
attack_record_dto_from_dict = AttackRecordDto.from_dict(attack_record_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


