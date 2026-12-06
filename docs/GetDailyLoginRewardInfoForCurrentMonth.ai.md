+++
title = "GetDailyLoginRewardInfoForCurrentMonth"
api_version = "101051"
category = "General"
+++

# GetDailyLoginRewardInfoForCurrentMonth

Returns the ID, quantity, and milestone status of the daily login reward for the specified index.

## Signature

```lua
GetDailyLoginRewardInfoForCurrentMonth(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the daily login reward to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward item. |
| quantity | integer | The quantity of the reward item. |
| isMilestone | bool | Whether the reward is a milestone reward. |

## Example

```lua
local rewardId, quantity = GetDailyLoginRewardInfoForCurrentMonth(rewardIndex)
