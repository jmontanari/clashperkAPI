# LegendRankingThresholdsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**live** | [**LegendRankingThresholdsSnapShotDto**](LegendRankingThresholdsSnapShotDto.md) |  | 
**eod** | [**LegendRankingThresholdsSnapShotDto**](LegendRankingThresholdsSnapShotDto.md) |  | 
**history** | [**List[LegendRankingThresholdsSnapShotDto]**](LegendRankingThresholdsSnapShotDto.md) |  | 

## Example

```python
from clashperkapi.models.legend_ranking_thresholds_dto import LegendRankingThresholdsDto

# TODO update the JSON string below
json = "{}"
# create an instance of LegendRankingThresholdsDto from a JSON string
legend_ranking_thresholds_dto_instance = LegendRankingThresholdsDto.from_json(json)
# print the JSON string representation of the object
print(LegendRankingThresholdsDto.to_json())

# convert the object into a dict
legend_ranking_thresholds_dto_dict = legend_ranking_thresholds_dto_instance.to_dict()
# create an instance of LegendRankingThresholdsDto from a dict
legend_ranking_thresholds_dto_from_dict = LegendRankingThresholdsDto.from_dict(legend_ranking_thresholds_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


