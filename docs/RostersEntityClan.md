# RostersEntityClan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | **str** |  | 
**name** | **str** |  | 
**badge_url** | **str** |  | 

## Example

```python
from clashperkapi.models.rosters_entity_clan import RostersEntityClan

# TODO update the JSON string below
json = "{}"
# create an instance of RostersEntityClan from a JSON string
rosters_entity_clan_instance = RostersEntityClan.from_json(json)
# print the JSON string representation of the object
print(RostersEntityClan.to_json())

# convert the object into a dict
rosters_entity_clan_dict = rosters_entity_clan_instance.to_dict()
# create an instance of RostersEntityClan from a dict
rosters_entity_clan_from_dict = RostersEntityClan.from_dict(rosters_entity_clan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


