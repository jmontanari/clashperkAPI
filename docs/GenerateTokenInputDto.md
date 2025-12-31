# GenerateTokenInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roles** | [**List[UserRoles]**](UserRoles.md) |  | [default to ["user","admin","viewer","fetch:wars","fetch:clans","fetch:players","fetch:legends","fetch:links","manage:links","manage:rosters","manage:reminders"]]
**user_id** | **str** |  | 

## Example

```python
from clashperkapi.models.generate_token_input_dto import GenerateTokenInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of GenerateTokenInputDto from a JSON string
generate_token_input_dto_instance = GenerateTokenInputDto.from_json(json)
# print the JSON string representation of the object
print(GenerateTokenInputDto.to_json())

# convert the object into a dict
generate_token_input_dto_dict = generate_token_input_dto_instance.to_dict()
# create an instance of GenerateTokenInputDto from a dict
generate_token_input_dto_from_dict = GenerateTokenInputDto.from_dict(generate_token_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


