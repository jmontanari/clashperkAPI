# HandoffUserDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**roles** | [**List[UserRoles]**](UserRoles.md) |  | 
**user_id** | **str** |  | 
**display_name** | **str** |  | 
**username** | **str** |  | 
**is_bot** | **bool** |  | 
**guild_id** | **str** |  | 
**avatar_url** | **str** |  | 

## Example

```python
from clashperkapi.models.handoff_user_dto import HandoffUserDto

# TODO update the JSON string below
json = "{}"
# create an instance of HandoffUserDto from a JSON string
handoff_user_dto_instance = HandoffUserDto.from_json(json)
# print the JSON string representation of the object
print(HandoffUserDto.to_json())

# convert the object into a dict
handoff_user_dto_dict = handoff_user_dto_instance.to_dict()
# create an instance of HandoffUserDto from a dict
handoff_user_dto_from_dict = HandoffUserDto.from_dict(handoff_user_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


