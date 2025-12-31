# ClanHistoryItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[GlobalClanHistoryEntity]**](GlobalClanHistoryEntity.md) |  | 

## Example

```python
from clashperkapi.models.clan_history_items_dto import ClanHistoryItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of ClanHistoryItemsDto from a JSON string
clan_history_items_dto_instance = ClanHistoryItemsDto.from_json(json)
# print the JSON string representation of the object
print(ClanHistoryItemsDto.to_json())

# convert the object into a dict
clan_history_items_dto_dict = clan_history_items_dto_instance.to_dict()
# create an instance of ClanHistoryItemsDto from a dict
clan_history_items_dto_from_dict = ClanHistoryItemsDto.from_dict(clan_history_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


