# clashperkapi.AuthApi

All URIs are relative to */v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**login**](AuthApi.md#login) | **POST** /auth/login | Authenticate with your passKey to receive an accessToken required for authorized API requests.


# **login**
> LoginOkDto login(login_input_dto)

Authenticate with your passKey to receive an accessToken required for authorized API requests.

Authenticates a user using a `passKey` and returns an `accessToken` with a limited validity period (2 hours). Once the token expires, a new token must be generated.<br/><br/>The `accessToken` must be included in all protected API requests using the following header `Authorization: Bearer <accessToken>`

### Example


```python
import clashperkapi
from clashperkapi.models.login_input_dto import LoginInputDto
from clashperkapi.models.login_ok_dto import LoginOkDto
from clashperkapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /v1
# See configuration.py for a list of all supported configuration parameters.
configuration = clashperkapi.Configuration(
    host = "/v1"
)


# Enter a context with an instance of the API client
with clashperkapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = clashperkapi.AuthApi(api_client)
    login_input_dto = clashperkapi.LoginInputDto() # LoginInputDto | 

    try:
        # Authenticate with your passKey to receive an accessToken required for authorized API requests.
        api_response = api_instance.login(login_input_dto)
        print("The response of AuthApi->login:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthApi->login: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **login_input_dto** | [**LoginInputDto**](LoginInputDto.md)|  | 

### Return type

[**LoginOkDto**](LoginOkDto.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**500** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

