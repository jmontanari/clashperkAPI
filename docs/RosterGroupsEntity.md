# RosterGroupsEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**display_name** | **str** |  | 
**name** | **str** |  | 
**guild_id** | **str** |  | 
**selectable** | **bool** |  | 
**role_id** | **str** |  | [optional] 
**created_at** | **datetime** |  | 

## Example

```python
from clashperkapi.models.roster_groups_entity import RosterGroupsEntity

# TODO update the JSON string below
json = "{}"
# create an instance of RosterGroupsEntity from a JSON string
roster_groups_entity_instance = RosterGroupsEntity.from_json(json)
# print the JSON string representation of the object
print(RosterGroupsEntity.to_json())

# convert the object into a dict
roster_groups_entity_dict = roster_groups_entity_instance.to_dict()
# create an instance of RosterGroupsEntity from a dict
roster_groups_entity_from_dict = RosterGroupsEntity.from_dict(roster_groups_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


