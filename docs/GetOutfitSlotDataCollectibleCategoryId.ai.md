+++
title = "GetOutfitSlotDataCollectibleCategoryId"
api_version = "101051"
category = "Collectibles"
+++

# GetOutfitSlotDataCollectibleCategoryId

Returns the collectible category ID associated with the specified outfit slot.

## Signature

```lua
GetOutfitSlotDataCollectibleCategoryId(*[OutfitSlot|#OutfitSlot]* _outfitSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The outfit slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryId | integer | The integer ID of the collectible category. |

## Example

```lua
local weaponCategoryId = GetOutfitSlotDataCollectibleCategoryId(OUTFIT_SLOT_WEAPON_MAIN_HAND)
