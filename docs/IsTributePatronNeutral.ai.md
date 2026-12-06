+++
title = "IsTributePatronNeutral"
api_version = "101051"
category = "General"
+++

# IsTributePatronNeutral

Returns true if the specified tribute patron is neutral.

## Signature

```lua
IsTributePatronNeutral(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isNeutral | bool | True if the patron is neutral, false otherwise. |

## Example

```lua
local isNeutral = IsTributePatronNeutral(12345)
