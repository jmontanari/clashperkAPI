# GlobalClanHistoryEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**clan** | [**GlobalClanEntity**](GlobalClanEntity.md) |  | 
**player_tag** | **str** |  | 
**first_seen** | **datetime** |  | 
**last_seen** | **datetime** |  | 

## Example

```python
from clashperkapi.models.global_clan_history_entity import GlobalClanHistoryEntity

# TODO update the JSON string below
json = "{}"
# create an instance of GlobalClanHistoryEntity from a JSON string
global_clan_history_entity_instance = GlobalClanHistoryEntity.from_json(json)
# print the JSON string representation of the object
print(GlobalClanHistoryEntity.to_json())

# convert the object into a dict
global_clan_history_entity_dict = global_clan_history_entity_instance.to_dict()
# create an instance of GlobalClanHistoryEntity from a dict
global_clan_history_entity_from_dict = GlobalClanHistoryEntity.from_dict(global_clan_history_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


