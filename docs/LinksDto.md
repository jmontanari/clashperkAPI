# LinksDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**user_id** | **str** |  | 
**username** | **str** |  | 
**verified** | **bool** |  | 

## Example

```python
from clashperkapi.models.links_dto import LinksDto

# TODO update the JSON string below
json = "{}"
# create an instance of LinksDto from a JSON string
links_dto_instance = LinksDto.from_json(json)
# print the JSON string representation of the object
print(LinksDto.to_json())

# convert the object into a dict
links_dto_dict = links_dto_instance.to_dict()
# create an instance of LinksDto from a dict
links_dto_from_dict = LinksDto.from_dict(links_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


