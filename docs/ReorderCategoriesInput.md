# ReorderCategoriesInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**order** | **float** |  | 
**clans** | [**List[ReorderClansInput]**](ReorderClansInput.md) |  | 

## Example

```python
from clashperkapi.models.reorder_categories_input import ReorderCategoriesInput

# TODO update the JSON string below
json = "{}"
# create an instance of ReorderCategoriesInput from a JSON string
reorder_categories_input_instance = ReorderCategoriesInput.from_json(json)
# print the JSON string representation of the object
print(ReorderCategoriesInput.to_json())

# convert the object into a dict
reorder_categories_input_dict = reorder_categories_input_instance.to_dict()
# create an instance of ReorderCategoriesInput from a dict
reorder_categories_input_from_dict = ReorderCategoriesInput.from_dict(reorder_categories_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


