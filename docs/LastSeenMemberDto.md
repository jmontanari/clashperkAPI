# LastSeenMemberDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**clan** | [**LastSeenMemberClan**](LastSeenMemberClan.md) |  | [optional] 
**name** | **str** |  | 
**tag** | **str** |  | 
**last_seen** | **datetime** |  | 
**league_id** | **float** |  | 
**town_hall_level** | **float** |  | 
**scores** | [**LastSeenMemberDtoScores**](LastSeenMemberDtoScores.md) |  | 

## Example

```python
from clashperkapi.models.last_seen_member_dto import LastSeenMemberDto

# TODO update the JSON string below
json = "{}"
# create an instance of LastSeenMemberDto from a JSON string
last_seen_member_dto_instance = LastSeenMemberDto.from_json(json)
# print the JSON string representation of the object
print(LastSeenMemberDto.to_json())

# convert the object into a dict
last_seen_member_dto_dict = last_seen_member_dto_instance.to_dict()
# create an instance of LastSeenMemberDto from a dict
last_seen_member_dto_from_dict = LastSeenMemberDto.from_dict(last_seen_member_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


