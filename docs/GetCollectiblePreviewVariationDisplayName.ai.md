+++
title = "GetCollectiblePreviewVariationDisplayName"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePreviewVariationDisplayName

Returns the display name of a specific preview variation for a collectible.

## Signature

```lua
GetCollectiblePreviewVariationDisplayName(*integer* _collectibleDefId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The definition ID of the collectible. |
| variation | luaindex | The index of the preview variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the variation. |

## Example

```lua
local name = GetCollectiblePreviewVariationDisplayName(collectibleId, variationIndex)
