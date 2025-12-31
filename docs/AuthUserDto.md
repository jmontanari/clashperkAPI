# AuthUserDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roles** | [**List[UserRoles]**](UserRoles.md) |  | 
**user_id** | **str** |  | 
**display_name** | **str** |  | 
**is_bot** | **bool** |  | 

## Example

```python
from clashperkapi.models.auth_user_dto import AuthUserDto

# TODO update the JSON string below
json = "{}"
# create an instance of AuthUserDto from a JSON string
auth_user_dto_instance = AuthUserDto.from_json(json)
# print the JSON string representation of the object
print(AuthUserDto.to_json())

# convert the object into a dict
auth_user_dto_dict = auth_user_dto_instance.to_dict()
# create an instance of AuthUserDto from a dict
auth_user_dto_from_dict = AuthUserDto.from_dict(auth_user_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


