+++
title = "GetDailyLoginNumRewardsClaimedInMonth"
api_version = "101051"
category = "General"
+++

# GetDailyLoginNumRewardsClaimedInMonth

Returns the number of daily login rewards claimed in the current month.

## Signature

```lua
GetDailyLoginNumRewardsClaimedInMonth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewardsClaimed | integer | The number of daily login rewards claimed in the current month. |

## Example

```lua
local nextPotentialRewardIndex = GetDailyLoginNumRewardsClaimedInMonth() + 1
