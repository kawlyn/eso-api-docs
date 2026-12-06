+++
title = "GetOutfitSlotDataHiddenOutfitStyleCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetOutfitSlotDataHiddenOutfitStyleCollectibleId

Retrieves the collectible ID for the hidden outfit style associated with a specific outfit slot.

## Signature

```lua
GetOutfitSlotDataHiddenOutfitStyleCollectibleId([OutfitSlot|#OutfitSlot] outfitSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The outfit slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID of the hidden outfit style. |

## Example

```lua
local hiddenStyleCollectibleId = GetOutfitSlotDataHiddenOutfitStyleCollectibleId(slot)
