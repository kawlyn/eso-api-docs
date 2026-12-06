+++
title = "GetTamrielTomePremiumPlusRewardDescription"
api_version = "101051"
category = "General"
+++

# GetTamrielTomePremiumPlusRewardDescription

Returns the description string for the Premium Plus reward associated with the specified Tamriel Tome ID.

## Signature

```lua
GetTamrielTomePremiumPlusRewardDescription(*integer* _tamrielTomeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the Premium Plus reward. |

## Example

```lua
local description = GetTamrielTomePremiumPlusRewardDescription(tamrielTomeId)
