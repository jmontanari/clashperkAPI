# LeaderboardByTagsItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[LeaderboardByTagsDto]**](LeaderboardByTagsDto.md) |  | 

## Example

```python
from clashperkapi.models.leaderboard_by_tags_items_dto import LeaderboardByTagsItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of LeaderboardByTagsItemsDto from a JSON string
leaderboard_by_tags_items_dto_instance = LeaderboardByTagsItemsDto.from_json(json)
# print the JSON string representation of the object
print(LeaderboardByTagsItemsDto.to_json())

# convert the object into a dict
leaderboard_by_tags_items_dto_dict = leaderboard_by_tags_items_dto_instance.to_dict()
# create an instance of LeaderboardByTagsItemsDto from a dict
leaderboard_by_tags_items_dto_from_dict = LeaderboardByTagsItemsDto.from_dict(leaderboard_by_tags_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


