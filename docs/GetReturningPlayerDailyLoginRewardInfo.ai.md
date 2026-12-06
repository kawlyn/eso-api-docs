+++
title = "GetReturningPlayerDailyLoginRewardInfo"
api_version = "101051"
category = "General"
+++

# GetReturningPlayerDailyLoginRewardInfo

Returns the ID and quantity of a daily login reward at the specified index.

## Signature

```lua
GetReturningPlayerDailyLoginRewardInfo(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the daily login reward to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the daily login reward. |
| quantity | integer | The quantity of the daily login reward. |

## Example

```lua
local numDailyLoginRewards = GetNumReturningPlayerDailyLoginRewards()
for rewardIndex = 1, numDailyLoginRewards do
    local rewardId, quantity = GetReturningPlayerDailyLoginRewardInfo(rewardIndex)
end
