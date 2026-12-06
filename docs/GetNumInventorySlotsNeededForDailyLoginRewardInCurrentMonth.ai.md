+++
title = "GetNumInventorySlotsNeededForDailyLoginRewardInCurrentMonth"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumInventorySlotsNeededForDailyLoginRewardInCurrentMonth

Returns the number of inventory slots required to claim a specific daily login reward in the current month.

## Signature

```lua
GetNumInventorySlotsNeededForDailyLoginRewardInCurrentMonth(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | Index of the claimable daily login reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSlots | integer | The number of inventory slots needed to claim the reward. |

## Example

```lua
local numSlotsNeeded = GetNumInventorySlotsNeededForDailyLoginRewardInCurrentMonth(claimableRewardIndex)
