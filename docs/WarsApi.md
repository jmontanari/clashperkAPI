# clashperkapi.WarsApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_clan_war**](WarsApi.md#get_clan_war) | **GET** /wars/{clanTag}/{warId} | 
[**get_clan_war_league_for_clan**](WarsApi.md#get_clan_war_league_for_clan) | **GET** /wars/{clanTag}/clan-war-leagues/clan | 
[**get_clan_war_league_groups**](WarsApi.md#get_clan_war_league_groups) | **GET** /wars/{clanTag}/clan-war-leagues/groups | 


# **get_clan_war**
> ClanWarDto get_clan_war(clan_tag, war_id)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.clan_war_dto import ClanWarDto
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
    api_instance = clashperkapi.WarsApi(api_client)
    clan_tag = 'clan_tag_example' # str | 
    war_id = 'war_id_example' # str | 

    try:
        api_response = api_instance.get_clan_war(clan_tag, war_id)
        print("The response of WarsApi->get_clan_war:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WarsApi->get_clan_war: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clan_tag** | **str**|  | 
 **war_id** | **str**|  | 

### Return type

[**ClanWarDto**](ClanWarDto.md)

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

# **get_clan_war_league_for_clan**
> ClanWarLeaguesDto get_clan_war_league_for_clan(clan_tag)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.clan_war_leagues_dto import ClanWarLeaguesDto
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
    api_instance = clashperkapi.WarsApi(api_client)
    clan_tag = 'clan_tag_example' # str | 

    try:
        api_response = api_instance.get_clan_war_league_for_clan(clan_tag)
        print("The response of WarsApi->get_clan_war_league_for_clan:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WarsApi->get_clan_war_league_for_clan: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clan_tag** | **str**|  | 

### Return type

[**ClanWarLeaguesDto**](ClanWarLeaguesDto.md)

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

# **get_clan_war_league_groups**
> ClanWarLeaguesDto get_clan_war_league_groups(clan_tag)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.clan_war_leagues_dto import ClanWarLeaguesDto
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
    api_instance = clashperkapi.WarsApi(api_client)
    clan_tag = 'clan_tag_example' # str | 

    try:
        api_response = api_instance.get_clan_war_league_groups(clan_tag)
        print("The response of WarsApi->get_clan_war_league_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WarsApi->get_clan_war_league_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clan_tag** | **str**|  | 

### Return type

[**ClanWarLeaguesDto**](ClanWarLeaguesDto.md)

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

