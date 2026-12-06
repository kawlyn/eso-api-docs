+++
title = "GetNumCollectibleAsFurniturePreviewVariations"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectibleAsFurniturePreviewVariations

Returns the number of available variations for a collectible when viewed as furniture.

## Signature

```lua
GetNumCollectibleAsFurniturePreviewVariations(*integer* _collectibleDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of available variations. |

## Example

```lua
local numVariations = GetNumCollectibleAsFurniturePreviewVariations(collectibleDefId)
