# clashperkapi.LegendsApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_leaderboard**](LegendsApi.md#get_leaderboard) | **POST** /legends/leaderboard/query | 
[**get_legend_attacks**](LegendsApi.md#get_legend_attacks) | **POST** /legends/attacks/query | 
[**get_legend_attacks_by_player_tag**](LegendsApi.md#get_legend_attacks_by_player_tag) | **GET** /legends/{playerTag}/attacks | 
[**get_legend_ranking_thresholds**](LegendsApi.md#get_legend_ranking_thresholds) | **GET** /legends/ranking-thresholds | 


# **get_leaderboard**
> LeaderboardByTagsItemsDto get_leaderboard(leaderboard_by_tags_input_dto)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.leaderboard_by_tags_input_dto import LeaderboardByTagsInputDto
from clashperkapi.models.leaderboard_by_tags_items_dto import LeaderboardByTagsItemsDto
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
    api_instance = clashperkapi.LegendsApi(api_client)
    leaderboard_by_tags_input_dto = clashperkapi.LeaderboardByTagsInputDto() # LeaderboardByTagsInputDto | 

    try:
        api_response = api_instance.get_leaderboard(leaderboard_by_tags_input_dto)
        print("The response of LegendsApi->get_leaderboard:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LegendsApi->get_leaderboard: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **leaderboard_by_tags_input_dto** | [**LeaderboardByTagsInputDto**](LeaderboardByTagsInputDto.md)|  | 

### Return type

[**LeaderboardByTagsItemsDto**](LeaderboardByTagsItemsDto.md)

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

# **get_legend_attacks**
> LegendAttacksItemsDto get_legend_attacks(get_legend_attacks_input_dto)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.get_legend_attacks_input_dto import GetLegendAttacksInputDto
from clashperkapi.models.legend_attacks_items_dto import LegendAttacksItemsDto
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
    api_instance = clashperkapi.LegendsApi(api_client)
    get_legend_attacks_input_dto = clashperkapi.GetLegendAttacksInputDto() # GetLegendAttacksInputDto | 

    try:
        api_response = api_instance.get_legend_attacks(get_legend_attacks_input_dto)
        print("The response of LegendsApi->get_legend_attacks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LegendsApi->get_legend_attacks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_legend_attacks_input_dto** | [**GetLegendAttacksInputDto**](GetLegendAttacksInputDto.md)|  | 

### Return type

[**LegendAttacksItemsDto**](LegendAttacksItemsDto.md)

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

# **get_legend_attacks_by_player_tag**
> LegendAttacksDto get_legend_attacks_by_player_tag(player_tag)



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.legend_attacks_dto import LegendAttacksDto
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
    api_instance = clashperkapi.LegendsApi(api_client)
    player_tag = 'player_tag_example' # str | 

    try:
        api_response = api_instance.get_legend_attacks_by_player_tag(player_tag)
        print("The response of LegendsApi->get_legend_attacks_by_player_tag:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LegendsApi->get_legend_attacks_by_player_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **player_tag** | **str**|  | 

### Return type

[**LegendAttacksDto**](LegendAttacksDto.md)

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

# **get_legend_ranking_thresholds**
> LegendRankingThresholdsDto get_legend_ranking_thresholds()



### Example

* Bearer (JWT) Authentication (bearer):

```python
import clashperkapi
from clashperkapi.models.legend_ranking_thresholds_dto import LegendRankingThresholdsDto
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
    api_instance = clashperkapi.LegendsApi(api_client)

    try:
        api_response = api_instance.get_legend_ranking_thresholds()
        print("The response of LegendsApi->get_legend_ranking_thresholds:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LegendsApi->get_legend_ranking_thresholds: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**LegendRankingThresholdsDto**](LegendRankingThresholdsDto.md)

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

