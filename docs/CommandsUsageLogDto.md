# CommandsUsageLogDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **str** |  | 
**command_id** | **str** |  | 
**guild_id** | **str** |  | 
**created_at** | **float** |  | 

## Example

```python
from clashperkapi.models.commands_usage_log_dto import CommandsUsageLogDto

# TODO update the JSON string below
json = "{}"
# create an instance of CommandsUsageLogDto from a JSON string
commands_usage_log_dto_instance = CommandsUsageLogDto.from_json(json)
# print the JSON string representation of the object
print(CommandsUsageLogDto.to_json())

# convert the object into a dict
commands_usage_log_dto_dict = commands_usage_log_dto_instance.to_dict()
# create an instance of CommandsUsageLogDto from a dict
commands_usage_log_dto_from_dict = CommandsUsageLogDto.from_dict(commands_usage_log_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


