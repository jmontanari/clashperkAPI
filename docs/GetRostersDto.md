# GetRostersDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rosters** | [**List[RostersEntity]**](RostersEntity.md) |  | 
**categories** | [**List[RosterGroupsEntity]**](RosterGroupsEntity.md) |  | 

## Example

```python
from clashperkapi.models.get_rosters_dto import GetRostersDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetRostersDto from a JSON string
get_rosters_dto_instance = GetRostersDto.from_json(json)
# print the JSON string representation of the object
print(GetRostersDto.to_json())

# convert the object into a dict
get_rosters_dto_dict = get_rosters_dto_instance.to_dict()
# create an instance of GetRostersDto from a dict
get_rosters_dto_from_dict = GetRostersDto.from_dict(get_rosters_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


