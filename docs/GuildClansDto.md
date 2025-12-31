# GuildClansDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**guild_id** | **str** |  | 
**name** | **str** |  | 
**clans** | [**List[GuildClanDto]**](GuildClanDto.md) |  | 
**categories** | [**List[CategoryDto]**](CategoryDto.md) |  | 

## Example

```python
from clashperkapi.models.guild_clans_dto import GuildClansDto

# TODO update the JSON string below
json = "{}"
# create an instance of GuildClansDto from a JSON string
guild_clans_dto_instance = GuildClansDto.from_json(json)
# print the JSON string representation of the object
print(GuildClansDto.to_json())

# convert the object into a dict
guild_clans_dto_dict = guild_clans_dto_instance.to_dict()
# create an instance of GuildClansDto from a dict
guild_clans_dto_from_dict = GuildClansDto.from_dict(guild_clans_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


