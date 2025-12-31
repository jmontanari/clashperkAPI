# LeaderboardByTagsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**rank** | **float** |  | 
**trophies** | **float** |  | 

## Example

```python
from clashperkapi.models.leaderboard_by_tags_dto import LeaderboardByTagsDto

# TODO update the JSON string below
json = "{}"
# create an instance of LeaderboardByTagsDto from a JSON string
leaderboard_by_tags_dto_instance = LeaderboardByTagsDto.from_json(json)
# print the JSON string representation of the object
print(LeaderboardByTagsDto.to_json())

# convert the object into a dict
leaderboard_by_tags_dto_dict = leaderboard_by_tags_dto_instance.to_dict()
# create an instance of LeaderboardByTagsDto from a dict
leaderboard_by_tags_dto_from_dict = LeaderboardByTagsDto.from_dict(leaderboard_by_tags_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


