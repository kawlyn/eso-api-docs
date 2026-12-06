+++
title = "GetNumInventorySlotsNeededForLevelUpReward"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumInventorySlotsNeededForLevelUpReward

Calculates the number of inventory slots required to claim a level-up reward.

## Signature

```lua
GetNumInventorySlotsNeededForLevelUpReward(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the character or reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numInventorySlotsNeeded | integer | The number of inventory slots required to claim the level-up reward. |

## Example

```lua
local numFreeInventorySlotsNeeded = GetNumInventorySlotsNeededForLevelUpReward(rewardLevel)
