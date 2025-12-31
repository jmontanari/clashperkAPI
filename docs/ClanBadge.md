# ClanBadge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**large** | **str** |  | 
**small** | **str** |  | 
**medium** | **str** |  | 

## Example

```python
from clashperkapi.models.clan_badge import ClanBadge

# TODO update the JSON string below
json = "{}"
# create an instance of ClanBadge from a JSON string
clan_badge_instance = ClanBadge.from_json(json)
# print the JSON string representation of the object
print(ClanBadge.to_json())

# convert the object into a dict
clan_badge_dict = clan_badge_instance.to_dict()
# create an instance of ClanBadge from a dict
clan_badge_from_dict = ClanBadge.from_dict(clan_badge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


