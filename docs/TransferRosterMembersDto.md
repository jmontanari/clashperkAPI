# TransferRosterMembersDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roster** | [**RostersEntity**](RostersEntity.md) |  | 
**result** | [**List[TransferRosterMembersDtoResultInner]**](TransferRosterMembersDtoResultInner.md) |  | 

## Example

```python
from clashperkapi.models.transfer_roster_members_dto import TransferRosterMembersDto

# TODO update the JSON string below
json = "{}"
# create an instance of TransferRosterMembersDto from a JSON string
transfer_roster_members_dto_instance = TransferRosterMembersDto.from_json(json)
# print the JSON string representation of the object
print(TransferRosterMembersDto.to_json())

# convert the object into a dict
transfer_roster_members_dto_dict = transfer_roster_members_dto_instance.to_dict()
# create an instance of TransferRosterMembersDto from a dict
transfer_roster_members_dto_from_dict = TransferRosterMembersDto.from_dict(transfer_roster_members_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


