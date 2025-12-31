# HandoffTokenInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **str** |  | 
**guild_id** | **str** |  | 

## Example

```python
from clashperkapi.models.handoff_token_input_dto import HandoffTokenInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of HandoffTokenInputDto from a JSON string
handoff_token_input_dto_instance = HandoffTokenInputDto.from_json(json)
# print the JSON string representation of the object
print(HandoffTokenInputDto.to_json())

# convert the object into a dict
handoff_token_input_dto_dict = handoff_token_input_dto_instance.to_dict()
# create an instance of HandoffTokenInputDto from a dict
handoff_token_input_dto_from_dict = HandoffTokenInputDto.from_dict(handoff_token_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


