+++
title = "GetErrorString"
api_version = "101051"
category = "General"
+++

# GetErrorString

Returns the localized string associated with the provided error string ID.

## Signature

```lua
GetErrorString(*integer* _errorStringId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| errorStringId | integer | The ID of the error string to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringValue | string | The localized string corresponding to the provided ID. |

## Example

```lua
local errorText = GetErrorString(12345)
