# LastSeenDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[LastSeenMemberDto]**](LastSeenMemberDto.md) |  | 

## Example

```python
from clashperkapi.models.last_seen_dto import LastSeenDto

# TODO update the JSON string below
json = "{}"
# create an instance of LastSeenDto from a JSON string
last_seen_dto_instance = LastSeenDto.from_json(json)
# print the JSON string representation of the object
print(LastSeenDto.to_json())

# convert the object into a dict
last_seen_dto_dict = last_seen_dto_instance.to_dict()
# create an instance of LastSeenDto from a dict
last_seen_dto_from_dict = LastSeenDto.from_dict(last_seen_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


