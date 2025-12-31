# LoginInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pass_key** | **str** |  | 

## Example

```python
from clashperkapi.models.login_input_dto import LoginInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of LoginInputDto from a JSON string
login_input_dto_instance = LoginInputDto.from_json(json)
# print the JSON string representation of the object
print(LoginInputDto.to_json())

# convert the object into a dict
login_input_dto_dict = login_input_dto_instance.to_dict()
# create an instance of LoginInputDto from a dict
login_input_dto_from_dict = LoginInputDto.from_dict(login_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


