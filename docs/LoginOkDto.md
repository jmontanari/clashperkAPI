# LoginOkDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roles** | [**List[UserRoles]**](UserRoles.md) |  | 
**user_id** | **str** |  | 
**access_token** | **str** |  | 

## Example

```python
from clashperkapi.models.login_ok_dto import LoginOkDto

# TODO update the JSON string below
json = "{}"
# create an instance of LoginOkDto from a JSON string
login_ok_dto_instance = LoginOkDto.from_json(json)
# print the JSON string representation of the object
print(LoginOkDto.to_json())

# convert the object into a dict
login_ok_dto_dict = login_ok_dto_instance.to_dict()
# create an instance of LoginOkDto from a dict
login_ok_dto_from_dict = LoginOkDto.from_dict(login_ok_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


