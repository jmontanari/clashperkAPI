# RostersEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**category** | **str** |  | 
**name** | **str** |  | 
**guild_id** | **str** |  | 
**max_members** | **float** |  | [optional] 
**min_town_hall** | **float** |  | [optional] 
**max_town_hall** | **float** |  | [optional] 
**min_hero_levels** | **float** |  | [optional] 
**role_id** | **str** |  | [optional] 
**color_code** | **float** |  | [optional] 
**clan** | [**RostersEntityClan**](RostersEntityClan.md) |  | 
**members** | [**List[RosterMemberOfRostersEntity]**](RosterMemberOfRostersEntity.md) |  | 
**layout** | **str** |  | [optional] 
**sheet_id** | **str** |  | [optional] 
**closed** | **bool** |  | 
**start_time** | **datetime** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**sort_by** | **str** |  | [optional] 
**use_clan_alias** | **bool** |  | [optional] 
**allow_unlinked** | **bool** |  | [optional] 
**allow_multi_signup** | **bool** |  | [optional] 
**allow_category_selection** | **bool** |  | [optional] 
**last_updated** | **datetime** |  | 
**created_at** | **datetime** |  | 

## Example

```python
from clashperkapi.models.rosters_entity import RostersEntity

# TODO update the JSON string below
json = "{}"
# create an instance of RostersEntity from a JSON string
rosters_entity_instance = RostersEntity.from_json(json)
# print the JSON string representation of the object
print(RostersEntity.to_json())

# convert the object into a dict
rosters_entity_dict = rosters_entity_instance.to_dict()
# create an instance of RostersEntity from a dict
rosters_entity_from_dict = RostersEntity.from_dict(rosters_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


