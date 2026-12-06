+++
title = "GetOutfitSlotsForEquippedWeapons"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetOutfitSlotsForEquippedWeapons

Returns the outfit slots currently equipped for the main and off-hand weapons, including backup slots, for a specified actor category.

## Signature

```lua
GetOutfitSlotsForEquippedWeapons(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to query (e.g., player, companion). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mainHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot index of the equipped main-hand weapon. |
| offHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot index of the equipped off-hand weapon. |
| backupMainHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot index of the equipped backup main-hand weapon. |
| backupOffHandOutfitSlot | [OutfitSlot|#OutfitSlot]:nilable | The outfit slot index of the equipped backup off-hand weapon. |

## Example

```lua
local mainHandOutfitSlot, offHandOutfitSlot, backupMainHandOutfitSlot, backupOffHandOutfitSlot = GetOutfitSlotsForEquippedWeapons(CACT_PLAYER)
if mainHandOutfitSlot == 5 then
    d("Main hand is slot 5")
end
