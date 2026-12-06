+++
title = "GetCollectibleAsFurniturePreviewVariationDisplayName"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleAsFurniturePreviewVariationDisplayName

Returns the display name of a specific furniture variation for a collectible.

## Signature

```lua
GetCollectibleAsFurniturePreviewVariationDisplayName(*integer* _collectibleDefId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID. |
| variation | luaindex | The index of the furniture variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the furniture variation. |

## Example

```lua
local variationName = GetCollectibleAsFurniturePreviewVariationDisplayName(collectibleId, variationIndex)
