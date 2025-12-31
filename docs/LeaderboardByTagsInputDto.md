# LeaderboardByTagsInputDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**player_tags** | **List[str]** |  | 
**min_rank** | **float** |  | 
**max_rank** | **float** |  | 

## Example

```python
from clashperkapi.models.leaderboard_by_tags_input_dto import LeaderboardByTagsInputDto

# TODO update the JSON string below
json = "{}"
# create an instance of LeaderboardByTagsInputDto from a JSON string
leaderboard_by_tags_input_dto_instance = LeaderboardByTagsInputDto.from_json(json)
# print the JSON string representation of the object
print(LeaderboardByTagsInputDto.to_json())

# convert the object into a dict
leaderboard_by_tags_input_dto_dict = leaderboard_by_tags_input_dto_instance.to_dict()
# create an instance of LeaderboardByTagsInputDto from a dict
leaderboard_by_tags_input_dto_from_dict = LeaderboardByTagsInputDto.from_dict(leaderboard_by_tags_input_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


