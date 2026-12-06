+++
title = "GetOutfitStyleFreeConversionCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetOutfitStyleFreeConversionCollectibleId

Returns the collectible ID associated with a free outfit style conversion, or nil if none exists.

## Signature

```lua
GetOutfitStyleFreeConversionCollectibleId(*integer* _outfitStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| freeConversionCollectibleId | integer:nilable | The collectible ID for the free conversion, or nil if no free conversion is available. |

## Example

```lua
local collectibleId = GetOutfitStyleFreeConversionCollectibleId(outfitStyleId)
