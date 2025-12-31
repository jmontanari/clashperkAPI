# RosterMemberOfRostersEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**war_preference** | **str** |  | 
**category_id** | **str** |  | [optional] 
**name** | **str** |  | 
**tag** | **str** |  | 
**user_id** | **str** |  | 
**username** | **str** |  | 
**role** | **str** |  | 
**town_hall_level** | **float** |  | 
**heroes** | **object** |  | 
**trophies** | **float** |  | 
**clan** | [**RosterMemberOfRostersEntityClan**](RosterMemberOfRostersEntityClan.md) |  | [optional] 
**created_at** | **datetime** |  | 

## Example

```python
from clashperkapi.models.roster_member_of_rosters_entity import RosterMemberOfRostersEntity

# TODO update the JSON string below
json = "{}"
# create an instance of RosterMemberOfRostersEntity from a JSON string
roster_member_of_rosters_entity_instance = RosterMemberOfRostersEntity.from_json(json)
# print the JSON string representation of the object
print(RosterMemberOfRostersEntity.to_json())

# convert the object into a dict
roster_member_of_rosters_entity_dict = roster_member_of_rosters_entity_instance.to_dict()
# create an instance of RosterMemberOfRostersEntity from a dict
roster_member_of_rosters_entity_from_dict = RosterMemberOfRostersEntity.from_dict(roster_member_of_rosters_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


