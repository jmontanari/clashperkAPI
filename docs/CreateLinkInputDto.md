# CreateLinkInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tag** | **str** |  | 
**user_id** | **str** |  | 
**api_token** | **str** |  | 

## Example

```python
from clashperkapi.models.create_link_input_dto import CreateLinkInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of CreateLinkInputDto from a JSON string
create_link_input_dto_instance = CreateLinkInputDto.from_json(json)
# print the JSON string representation of the object
print(CreateLinkInputDto.to_json())

# convert the object into a dict
create_link_input_dto_dict = create_link_input_dto_instance.to_dict()
# create an instance of CreateLinkInputDto from a dict
create_link_input_dto_from_dict = CreateLinkInputDto.from_dict(create_link_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


