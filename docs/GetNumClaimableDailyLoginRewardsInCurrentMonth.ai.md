+++
title = "GetNumClaimableDailyLoginRewardsInCurrentMonth"
api_version = "101051"
category = "General"
+++

# GetNumClaimableDailyLoginRewardsInCurrentMonth

Returns the number of daily login rewards that can be claimed in the current month.

## Signature

```lua
GetNumClaimableDailyLoginRewardsInCurrentMonth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numClaimable | integer | The number of daily login rewards that can be claimed in the current month. |

## Example

```lua
local numRewards = GetNumClaimableDailyLoginRewardsInCurrentMonth()
if currentDay > numRewards then
    -- Handle locked or desaturated state
end
