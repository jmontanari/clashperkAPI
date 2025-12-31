# clashperkapi.LinksApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_links**](LinksApi.md#get_links) | **POST** /links/query | Get links by playerTags or userIds
[**link**](LinksApi.md#link) | **POST** /links | 
[**unlink**](LinksApi.md#unlink) | **DELETE** /links/{playerTag} | 


# **get_links**
> List[LinksDto] get_links(get_links_input_dto)

Get links by playerTags or userIds

 ``` You can send either \"playerTags\" or \"userIds\", not both or none. Max size is 100. ```

### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.get_links_input_dto import GetLinksInputDto
from clashperkapi.models.links_dto import LinksDto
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
    api_instance = clashperkapi.LinksApi(api_client)
    get_links_input_dto = clashperkapi.GetLinksInputDto() # GetLinksInputDto | 

    try:
        # Get links by playerTags or userIds
        api_response = api_instance.get_links(get_links_input_dto)
        print("The response of LinksApi->get_links:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LinksApi->get_links: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_links_input_dto** | [**GetLinksInputDto**](GetLinksInputDto.md)|  | 

### Return type

[**List[LinksDto]**](LinksDto.md)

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

# **link**
> link(create_link_input_dto)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.create_link_input_dto import CreateLinkInputDto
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
    api_instance = clashperkapi.LinksApi(api_client)
    create_link_input_dto = clashperkapi.CreateLinkInputDto() # CreateLinkInputDto | 

    try:
        api_instance.link(create_link_input_dto)
    except Exception as e:
        print("Exception when calling LinksApi->link: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_link_input_dto** | [**CreateLinkInputDto**](CreateLinkInputDto.md)|  | 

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
**201** |  |  -  |
**500** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unlink**
> unlink(player_tag)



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
    api_instance = clashperkapi.LinksApi(api_client)
    player_tag = 'player_tag_example' # str | 

    try:
        api_instance.unlink(player_tag)
    except Exception as e:
        print("Exception when calling LinksApi->unlink: %s\n" % e)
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

