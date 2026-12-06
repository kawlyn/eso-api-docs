+++
title = "GetTotalApplyCostForOutfitSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetTotalApplyCostForOutfitSlots

Calculates the total gold cost to apply changes to outfit slots.

## Signature

```lua
GetTotalApplyCostForOutfitSlots([GameplayActorCategory|#GameplayActorCategory] actorCategory, luaindex outfitIndex, [OutfitSlot|#OutfitSlot] outfitSlot, integer collectibleId, integer changedDyeCount)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor. |
| outfitIndex | luaindex | The index of the outfit. |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The specific outfit slot. |
| collectibleId | integer | The collectible ID. |
| changedDyeCount | integer | The number of changed dye slots. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalCostGold | integer | The total gold cost required to apply the changes. |

## Example

```lua
local totalCost = GetTotalApplyCostForOutfitSlots(PLAYER, 0, EQUIP_SLOT_HEAD, 12345, 1)
