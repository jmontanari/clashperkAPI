# GuildClanDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**category_id** | **str** |  | [optional] 
**name** | **str** |  | 
**tag** | **str** |  | 
**order** | **float** |  | 

## Example

```python
from clashperkapi.models.guild_clan_dto import GuildClanDto

# TODO update the JSON string below
json = "{}"
# create an instance of GuildClanDto from a JSON string
guild_clan_dto_instance = GuildClanDto.from_json(json)
# print the JSON string representation of the object
print(GuildClanDto.to_json())

# convert the object into a dict
guild_clan_dto_dict = guild_clan_dto_instance.to_dict()
# create an instance of GuildClanDto from a dict
guild_clan_dto_from_dict = GuildClanDto.from_dict(guild_clan_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


