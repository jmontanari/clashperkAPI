# CommandsUsageLogItemsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[CommandsUsageLogDto]**](CommandsUsageLogDto.md) |  | 

## Example

```python
from clashperkapi.models.commands_usage_log_items_dto import CommandsUsageLogItemsDto

# TODO update the JSON string below
json = "{}"
# create an instance of CommandsUsageLogItemsDto from a JSON string
commands_usage_log_items_dto_instance = CommandsUsageLogItemsDto.from_json(json)
# print the JSON string representation of the object
print(CommandsUsageLogItemsDto.to_json())

# convert the object into a dict
commands_usage_log_items_dto_dict = commands_usage_log_items_dto_instance.to_dict()
# create an instance of CommandsUsageLogItemsDto from a dict
commands_usage_log_items_dto_from_dict = CommandsUsageLogItemsDto.from_dict(commands_usage_log_items_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


