+++
title = "GetApplyCostForIndividualOutfitSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetApplyCostForIndividualOutfitSlot

Calculates the gold cost required to apply a specific change to an outfit slot, accounting for dye changes and collectible requirements.

## Signature

```lua
GetApplyCostForIndividualOutfitSlot([GameplayActorCategory|#GameplayActorCategory] actorCategory, luaindex outfitIndex, [OutfitSlot|#OutfitSlot] outfitSlot, integer collectibleId, integer changedDyeCount)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor (e.g., Player, Companion). |
| outfitIndex | luaindex | The index of the outfit. |
| outfitSlot | [OutfitSlot|#OutfitSlot] | The specific slot within the outfit. |
| collectibleId | integer | The ID of the collectible associated with the change. |
| changedDyeCount | integer | The number of dye changes pending. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| applyCostGold | integer | The total gold cost required to apply the change. |

## Example

```lua
function ZO_OutfitSlotManipulator:GetPendingChangeCost()
    if self:IsAnyChangePending() then
        return GetApplyCostForIndividualOutfitSlot(self.owner:GetActorCategory(), self.owner:GetOutfitIndex(), self.outfitSlotIndex, self.pendingCollectibleId, self:GetNumPendingDyeChanges())
    else
        return 0
    end
end
