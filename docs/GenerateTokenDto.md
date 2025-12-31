# GenerateTokenDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roles** | [**List[UserRoles]**](UserRoles.md) |  | 
**user_id** | **str** |  | 
**access_token** | **str** |  | 
**pass_key** | **str** |  | 
**is_bot** | **bool** |  | 
**display_name** | **str** |  | 

## Example

```python
from clashperkapi.models.generate_token_dto import GenerateTokenDto

# TODO update the JSON string below
json = "{}"
# create an instance of GenerateTokenDto from a JSON string
generate_token_dto_instance = GenerateTokenDto.from_json(json)
# print the JSON string representation of the object
print(GenerateTokenDto.to_json())

# convert the object into a dict
generate_token_dto_dict = generate_token_dto_instance.to_dict()
# create an instance of GenerateTokenDto from a dict
generate_token_dto_from_dict = GenerateTokenDto.from_dict(generate_token_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


