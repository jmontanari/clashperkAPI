# LegendRankingThresholdsSnapShotDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **str** |  | 
**thresholds** | [**List[ThresholdsDto]**](ThresholdsDto.md) |  | 

## Example

```python
from clashperkapi.models.legend_ranking_thresholds_snap_shot_dto import LegendRankingThresholdsSnapShotDto

# TODO update the JSON string below
json = "{}"
# create an instance of LegendRankingThresholdsSnapShotDto from a JSON string
legend_ranking_thresholds_snap_shot_dto_instance = LegendRankingThresholdsSnapShotDto.from_json(json)
# print the JSON string representation of the object
print(LegendRankingThresholdsSnapShotDto.to_json())

# convert the object into a dict
legend_ranking_thresholds_snap_shot_dto_dict = legend_ranking_thresholds_snap_shot_dto_instance.to_dict()
# create an instance of LegendRankingThresholdsSnapShotDto from a dict
legend_ranking_thresholds_snap_shot_dto_from_dict = LegendRankingThresholdsSnapShotDto.from_dict(legend_ranking_thresholds_snap_shot_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


