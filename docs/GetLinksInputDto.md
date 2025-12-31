# GetLinksInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tags** | **List[str]** |  | [optional] 
**user_ids** | **List[str]** |  | [optional] 

## Example

```python
from clashperkapi.models.get_links_input_dto import GetLinksInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetLinksInputDto from a JSON string
get_links_input_dto_instance = GetLinksInputDto.from_json(json)
# print the JSON string representation of the object
print(GetLinksInputDto.to_json())

# convert the object into a dict
get_links_input_dto_dict = get_links_input_dto_instance.to_dict()
# create an instance of GetLinksInputDto from a dict
get_links_input_dto_from_dict = GetLinksInputDto.from_dict(get_links_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


