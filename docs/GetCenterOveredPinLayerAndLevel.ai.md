+++
title = "GetCenterOveredPinLayerAndLevel"
api_version = "101051"
category = "General"
+++

# GetCenterOveredPinLayerAndLevel

Returns the draw layer and level for a specific center-overed pin index.

## Signature

```lua
GetCenterOveredPinLayerAndLevel(luaindex centerOveredPinIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerOveredPinIndex | luaindex | The index of the center-overed pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| drawLayer | [DrawLayer|#DrawLayer] | The draw layer of the pin. |
| drawLevel | integer | The draw level of the pin. |

## Example

```lua
local drawLayer, drawLevel = self.container:GetCenterOveredPinLayerAndLevel(i)
