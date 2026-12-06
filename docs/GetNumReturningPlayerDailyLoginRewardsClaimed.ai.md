+++
title = "GetNumReturningPlayerDailyLoginRewardsClaimed"
api_version = "101051"
category = "General"
+++

# GetNumReturningPlayerDailyLoginRewardsClaimed

Returns the number of daily login rewards that have already been claimed by the player.

## Signature

```lua
GetNumReturningPlayerDailyLoginRewardsClaimed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numClaimedLoginRewards | integer | Returns the number of daily login rewards that have been claimed. |

## Example

```lua
local numClaimedRewards = GetNumReturningPlayerDailyLoginRewardsClaimed()
