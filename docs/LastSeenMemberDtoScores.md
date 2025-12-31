# LastSeenMemberDtoScores


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**last24h** | **float** |  | 
**last30d** | **float** |  | 

## Example

```python
from clashperkapi.models.last_seen_member_dto_scores import LastSeenMemberDtoScores

# TODO update the JSON string below
json = "{}"
# create an instance of LastSeenMemberDtoScores from a JSON string
last_seen_member_dto_scores_instance = LastSeenMemberDtoScores.from_json(json)
# print the JSON string representation of the object
print(LastSeenMemberDtoScores.to_json())

# convert the object into a dict
last_seen_member_dto_scores_dict = last_seen_member_dto_scores_instance.to_dict()
# create an instance of LastSeenMemberDtoScores from a dict
last_seen_member_dto_scores_from_dict = LastSeenMemberDtoScores.from_dict(last_seen_member_dto_scores_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


