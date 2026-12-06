+++
title = "IsDailyLoginRewardInCurrentMonthClaimed"
api_version = "101051"
category = "General"
+++

# IsDailyLoginRewardInCurrentMonthClaimed

Checks whether a specific daily login reward for the current month has been claimed.

## Signature

```lua
IsDailyLoginRewardInCurrentMonthClaimed(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the daily login reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isClaimed | bool | True if the reward has been claimed, false otherwise. |

## Example

```lua
local isRewardClaimed = IsDailyLoginRewardInCurrentMonthClaimed(data.day)
