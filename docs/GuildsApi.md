# clashperkapi.GuildsApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_guild_clans**](GuildsApi.md#get_guild_clans) | **GET** /guilds/{guildId}/clans | 
[**list_members**](GuildsApi.md#list_members) | **GET** /guilds/{guildId}/members/list | 
[**reorder_guild_clans**](GuildsApi.md#reorder_guild_clans) | **PATCH** /guilds/{guildId}/clans/reorder | 


# **get_guild_clans**
> GuildClansDto get_guild_clans(guild_id)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.guild_clans_dto import GuildClansDto
from clashperkapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /v1
# See configuration.py for a list of all supported configuration parameters.
configuration = clashperkapi.Configuration(
    host = "/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearer
configuration = clashperkapi.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with clashperkapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clashperkapi.GuildsApi(api_client)
    guild_id = 'guild_id_example' # str | 

    try:
        api_response = api_instance.get_guild_clans(guild_id)
        print("The response of GuildsApi->get_guild_clans:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GuildsApi->get_guild_clans: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **guild_id** | **str**|  | 

### Return type

[**GuildClansDto**](GuildClansDto.md)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**500** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_members**
> List[object] list_members(guild_id, query)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /v1
# See configuration.py for a list of all supported configuration parameters.
configuration = clashperkapi.Configuration(
    host = "/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearer
configuration = clashperkapi.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with clashperkapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clashperkapi.GuildsApi(api_client)
    guild_id = 'guild_id_example' # str | 
    query = 'query_example' # str | 

    try:
        api_response = api_instance.list_members(guild_id, query)
        print("The response of GuildsApi->list_members:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GuildsApi->list_members: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **guild_id** | **str**|  | 
 **query** | **str**|  | 

### Return type

**List[object]**

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**500** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **reorder_guild_clans**
> reorder_guild_clans(guild_id, reorder_clan_categories_input)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.reorder_clan_categories_input import ReorderClanCategoriesInput
from clashperkapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /v1
# See configuration.py for a list of all supported configuration parameters.
configuration = clashperkapi.Configuration(
    host = "/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearer
configuration = clashperkapi.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with clashperkapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clashperkapi.GuildsApi(api_client)
    guild_id = 'guild_id_example' # str | 
    reorder_clan_categories_input = clashperkapi.ReorderClanCategoriesInput() # ReorderClanCategoriesInput | 

    try:
        api_instance.reorder_guild_clans(guild_id, reorder_clan_categories_input)
    except Exception as e:
        print("Exception when calling GuildsApi->reorder_guild_clans: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **guild_id** | **str**|  | 
 **reorder_clan_categories_input** | [**ReorderClanCategoriesInput**](ReorderClanCategoriesInput.md)|  | 

### Return type

void (empty response body)

### Authorization

[bearer](../README.md#bearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**500** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

