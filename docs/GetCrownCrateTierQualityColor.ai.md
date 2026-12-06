+++
title = "GetCrownCrateTierQualityColor"
api_version = "101051"
category = "General"
+++

# GetCrownCrateTierQualityColor

Returns the red, green, and blue color components for a specific Crown Crate tier.

## Signature

```lua
GetCrownCrateTierQualityColor(integer crownCrateTierId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crownCrateTierId | integer | The ID of the Crown Crate tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | The red color component. |
| g | number | The green color component. |
| b | number | The blue color component. |

## Example

```lua
local color = ZO_ColorDef:New(GetCrownCrateTierQualityColor(1))
