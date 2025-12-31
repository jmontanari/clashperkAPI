# CategoryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**display_name** | **str** |  | 
**order** | **float** |  | 
**clans** | [**List[GuildClanDto]**](GuildClanDto.md) |  | 

## Example

```python
from clashperkapi.models.category_dto import CategoryDto

# TODO update the JSON string below
json = "{}"
# create an instance of CategoryDto from a JSON string
category_dto_instance = CategoryDto.from_json(json)
# print the JSON string representation of the object
print(CategoryDto.to_json())

# convert the object into a dict
category_dto_dict = category_dto_instance.to_dict()
# create an instance of CategoryDto from a dict
category_dto_from_dict = CategoryDto.from_dict(category_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


