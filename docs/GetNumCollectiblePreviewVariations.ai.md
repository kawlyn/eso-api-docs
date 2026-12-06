+++
title = "GetNumCollectiblePreviewVariations"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectiblePreviewVariations

Returns the number of available preview variations for a specific collectible definition ID.

## Signature

```lua
GetNumCollectiblePreviewVariations(*integer* _collectibleDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID to check for variations. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of available preview variations for the collectible. |

## Example

```lua
local count = GetNumCollectiblePreviewVariations(collectibleId)
