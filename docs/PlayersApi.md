# clashperkapi.PlayersApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_player_account**](PlayersApi.md#add_player_account) | **PUT** /players/{playerTag} | 
[**aggregate_attack_history**](PlayersApi.md#aggregate_attack_history) | **GET** /players/{playerTag}/wars/aggregate | 
[**aggregate_clan_war_league_history**](PlayersApi.md#aggregate_clan_war_league_history) | **GET** /players/{playerTag}/clan-war-leagues/aggregate | 
[**get_attack_history**](PlayersApi.md#get_attack_history) | **GET** /players/{playerTag}/wars | 
[**get_clan_history**](PlayersApi.md#get_clan_history) | **GET** /players/{playerTag}/history | 


# **add_player_account**
> add_player_account(player_tag)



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
    api_instance = clashperkapi.PlayersApi(api_client)
    player_tag = 'player_tag_example' # str | 

    try:
        api_instance.add_player_account(player_tag)
    except Exception as e:
        print("Exception when calling PlayersApi->add_player_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 

### Return type

void (empty response body)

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

# **aggregate_attack_history**
> AggregateAttackHistoryItemsDto aggregate_attack_history(player_tag, start_date)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.aggregate_attack_history_items_dto import AggregateAttackHistoryItemsDto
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
    api_instance = clashperkapi.PlayersApi(api_client)
    player_tag = 'player_tag_example' # str | 
    start_date = '2013-10-20T19:20:30+01:00' # datetime | Date string or timestamp in milliseconds

    try:
        api_response = api_instance.aggregate_attack_history(player_tag, start_date)
        print("The response of PlayersApi->aggregate_attack_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayersApi->aggregate_attack_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 
 **start_date** | **datetime**| Date string or timestamp in milliseconds | 

### Return type

[**AggregateAttackHistoryItemsDto**](AggregateAttackHistoryItemsDto.md)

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

# **aggregate_clan_war_league_history**
> List[object] aggregate_clan_war_league_history(player_tag, start_date)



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
    api_instance = clashperkapi.PlayersApi(api_client)
    player_tag = 'player_tag_example' # str | 
    start_date = '2013-10-20T19:20:30+01:00' # datetime | Date string or timestamp in milliseconds

    try:
        api_response = api_instance.aggregate_clan_war_league_history(player_tag, start_date)
        print("The response of PlayersApi->aggregate_clan_war_league_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayersApi->aggregate_clan_war_league_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 
 **start_date** | **datetime**| Date string or timestamp in milliseconds | 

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

# **get_attack_history**
> AttackHistoryItemsDto get_attack_history(player_tag, start_date)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.attack_history_items_dto import AttackHistoryItemsDto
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
    api_instance = clashperkapi.PlayersApi(api_client)
    player_tag = 'player_tag_example' # str | 
    start_date = '2013-10-20T19:20:30+01:00' # datetime | Date string or timestamp in milliseconds

    try:
        api_response = api_instance.get_attack_history(player_tag, start_date)
        print("The response of PlayersApi->get_attack_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayersApi->get_attack_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 
 **start_date** | **datetime**| Date string or timestamp in milliseconds | 

### Return type

[**AttackHistoryItemsDto**](AttackHistoryItemsDto.md)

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

# **get_clan_history**
> ClanHistoryItemsDto get_clan_history(player_tag)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.clan_history_items_dto import ClanHistoryItemsDto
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
    api_instance = clashperkapi.PlayersApi(api_client)
    player_tag = 'player_tag_example' # str | 

    try:
        api_response = api_instance.get_clan_history(player_tag)
        print("The response of PlayersApi->get_clan_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayersApi->get_clan_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 

### Return type

[**ClanHistoryItemsDto**](ClanHistoryItemsDto.md)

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

