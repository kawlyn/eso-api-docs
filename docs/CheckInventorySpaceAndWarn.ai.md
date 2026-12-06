+++
title = "CheckInventorySpaceAndWarn"
api_version = "101051"
category = "General"
+++

# CheckInventorySpaceAndWarn

Checks if the player has enough inventory space for a specified number of items and displays a warning if space is insufficient.

## Signature

```lua
CheckInventorySpaceAndWarn(*integer* _numItems_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of items to check for available inventory space. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| haveSpace | bool | True if there is enough space, false otherwise. |

## Example

```lua
local numFreeInventorySlotsNeeded = GetNumInventorySlotsNeededForLevelUpReward(1)
if CheckInventorySpaceAndWarn(numFreeInventorySlotsNeeded) then
    ClaimPendingLevelUpReward()
    PlaySound(SOUNDS.LEVEL_UP_REWARD_CLAIM)
end
