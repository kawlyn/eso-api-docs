+++
title = "GetNumMarketProductCollectiblePreviewActions"
api_version = "101051"
category = "Collectibles"
+++

# GetNumMarketProductCollectiblePreviewActions

Returns the number of preview actions available for a specific market product and variation.

## Signature

```lua
GetNumMarketProductCollectiblePreviewActions(*integer* _marketProductId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of preview actions available. |

## Example

```lua
local marketProductId = 12345
local variationIndex = 1
local numActions = GetNumMarketProductCollectiblePreviewActions(marketProductId, variationIndex)
