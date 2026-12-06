+++
title = "GetUniversalStyleId"
api_version = "101051"
category = "General"
+++

# GetUniversalStyleId

Returns the integer ID of the universal style.

## Signature

```lua
GetUniversalStyleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| universalStyleId | integer | Returns the integer ID of the universal style. |

## Example

```lua
local universalStyleItemCount = GetCurrentSmithingStyleItemCount(GetUniversalStyleId())
