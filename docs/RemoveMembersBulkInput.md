# RemoveMembersBulkInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tags** | **List[str]** |  | 

## Example

```python
from clashperkapi.models.remove_members_bulk_input import RemoveMembersBulkInput

# TODO update the JSON string below
json = "{}"
# create an instance of RemoveMembersBulkInput from a JSON string
remove_members_bulk_input_instance = RemoveMembersBulkInput.from_json(json)
# print the JSON string representation of the object
print(RemoveMembersBulkInput.to_json())

# convert the object into a dict
remove_members_bulk_input_dict = remove_members_bulk_input_instance.to_dict()
# create an instance of RemoveMembersBulkInput from a dict
remove_members_bulk_input_from_dict = RemoveMembersBulkInput.from_dict(remove_members_bulk_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


