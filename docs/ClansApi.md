# clashperkapi.ClansApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_last_seen**](ClansApi.md#get_last_seen) | **GET** /clans/{clanTag}/lastseen | 


# **get_last_seen**
> LastSeenDto get_last_seen(clan_tag)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.last_seen_dto import LastSeenDto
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
    api_instance = clashperkapi.ClansApi(api_client)
    clan_tag = 'clan_tag_example' # str | 

    try:
        api_response = api_instance.get_last_seen(clan_tag)
        print("The response of ClansApi->get_last_seen:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ClansApi->get_last_seen: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **clan_tag** | **str**|  | 

### Return type

[**LastSeenDto**](LastSeenDto.md)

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

