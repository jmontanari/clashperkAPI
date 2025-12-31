# AttackRecordDtoDefender


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**town_hall_level** | **float** |  | 
**map_position** | **float** |  | 

## Example

```python
from clashperkapi.models.attack_record_dto_defender import AttackRecordDtoDefender

# TODO update the JSON string below
json = "{}"
# create an instance of AttackRecordDtoDefender from a JSON string
attack_record_dto_defender_instance = AttackRecordDtoDefender.from_json(json)
# print the JSON string representation of the object
print(AttackRecordDtoDefender.to_json())

# convert the object into a dict
attack_record_dto_defender_dict = attack_record_dto_defender_instance.to_dict()
# create an instance of AttackRecordDtoDefender from a dict
attack_record_dto_defender_from_dict = AttackRecordDtoDefender.from_dict(attack_record_dto_defender_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


