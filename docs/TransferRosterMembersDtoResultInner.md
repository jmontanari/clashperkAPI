# TransferRosterMembersDtoResultInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player** | [**TransferRosterMembersDtoResultInnerPlayer**](TransferRosterMembersDtoResultInnerPlayer.md) |  | 
**success** | **bool** |  | 
**message** | **str** |  | 

## Example

```python
from clashperkapi.models.transfer_roster_members_dto_result_inner import TransferRosterMembersDtoResultInner

# TODO update the JSON string below
json = "{}"
# create an instance of TransferRosterMembersDtoResultInner from a JSON string
transfer_roster_members_dto_result_inner_instance = TransferRosterMembersDtoResultInner.from_json(json)
# print the JSON string representation of the object
print(TransferRosterMembersDtoResultInner.to_json())

# convert the object into a dict
transfer_roster_members_dto_result_inner_dict = transfer_roster_members_dto_result_inner_instance.to_dict()
# create an instance of TransferRosterMembersDtoResultInner from a dict
transfer_roster_members_dto_result_inner_from_dict = TransferRosterMembersDtoResultInner.from_dict(transfer_roster_members_dto_result_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


