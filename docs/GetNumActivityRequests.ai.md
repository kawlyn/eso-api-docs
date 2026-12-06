+++
title = "GetNumActivityRequests"
api_version = "101051"
category = "General"
+++

# GetNumActivityRequests

Returns the number of active activity requests.

## Signature

```lua
GetNumActivityRequests()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequests | integer | The number of active activity requests. |

## Example

```lua
local activeRequests = GetNumActivityRequests()
