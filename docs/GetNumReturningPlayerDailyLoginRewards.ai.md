+++
title = "GetNumReturningPlayerDailyLoginRewards"
api_version = "101051"
category = "General"
+++

# GetNumReturningPlayerDailyLoginRewards

Returns the total number of daily login rewards available for a returning player.

## Signature

```lua
GetNumReturningPlayerDailyLoginRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLoginRewards | integer | The total number of daily login rewards available for a returning player. |

## Example

```lua
local numDailyLoginRewards = GetNumReturningPlayerDailyLoginRewards()
for rewardIndex = 1, numDailyLoginRewards do
    local rewardId, quantity = GetReturningPlayerDailyLoginRewardInfo(rewardIndex)
end
