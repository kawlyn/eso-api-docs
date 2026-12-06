+++
title = "CanEquippedItemBeShownInOutfitSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# CanEquippedItemBeShownInOutfitSlot

Checks whether an equipped item can be displayed in a specific outfit slot.

## Signature

```lua
CanEquippedItemBeShownInOutfitSlot(actorCategory, equipSlot, outfitSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | GameplayActorCategory | The category of the actor (e.g., player). |
| equipSlot | EquipSlot | The equipment slot to check. |
| outfitSlot | OutfitSlot | The outfit slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canShowItem | bool | True if the item can be shown, false otherwise. |

## Example

```lua
local actorCategory = GAMEPLAY_ACTOR_CATEGORY_PLAYER
local equipSlot = EQUIP_SLOT_MAIN_HAND
local outfitSlot = 1

if CanEquippedItemBeShownInOutfitSlot(actorCategory, equipSlot, outfitSlot) then
    -- Logic to handle the item
end
