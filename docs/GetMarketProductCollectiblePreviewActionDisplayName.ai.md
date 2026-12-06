+++
title = "GetMarketProductCollectiblePreviewActionDisplayName"
api_version = "101051"
category = "Collectibles"
+++

# GetMarketProductCollectiblePreviewActionDisplayName

Returns the display name of a specific action for a collectible preview associated with a market product.

## Signature

```lua
GetMarketProductCollectiblePreviewActionDisplayName(integer marketProductId, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| variation | luaindex | The index of the variation. |
| action | luaindex | The index of the action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action. |

## Example

```lua
local previewActionDisplayName = GetMarketProductCollectiblePreviewActionDisplayName(marketProductId, variationIndex, actionIndex)
