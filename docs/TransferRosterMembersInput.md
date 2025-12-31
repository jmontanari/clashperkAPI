# TransferRosterMembersInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tags** | **List[str]** |  | 
**new_roster_id** | **str** |  | 
**new_group_id** | **str** |  | 

## Example

```python
from clashperkapi.models.transfer_roster_members_input import TransferRosterMembersInput

# TODO update the JSON string below
json = "{}"
# create an instance of TransferRosterMembersInput from a JSON string
transfer_roster_members_input_instance = TransferRosterMembersInput.from_json(json)
# print the JSON string representation of the object
print(TransferRosterMembersInput.to_json())

# convert the object into a dict
transfer_roster_members_input_dict = transfer_roster_members_input_instance.to_dict()
# create an instance of TransferRosterMembersInput from a dict
transfer_roster_members_input_from_dict = TransferRosterMembersInput.from_dict(transfer_roster_members_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


