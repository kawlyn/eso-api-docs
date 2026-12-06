+++
title = "GetTimeUntilNextReturningPlayerDailyLoginRewardClaimS"
api_version = "101051"
category = "General"
+++

# GetTimeUntilNextReturningPlayerDailyLoginRewardClaimS

Returns the time in seconds until the next returning player daily login reward can be claimed.

## Signature

```lua
GetTimeUntilNextReturningPlayerDailyLoginRewardClaimS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeUntilNextRewardClaimS | integer | Time in seconds until the next reward can be claimed. |

## Example

```lua
local timeRemaining = GetTimeUntilNextReturningPlayerDailyLoginRewardClaimS()
timeRemaining = ZO_FormatTime(timeRemaining, TIME_FORMAT_STYLE_SHOW_LARGEST_UNIT_DESCRIPTIVE, TIME_FORMAT_PRECISION_SECONDS)
return zo_strformat(SI_RETURNING_PLAYER_DAILY_LOGIN_REWARDS_NEXT_CLAIMABLE_LABEL, ZO_SELECTED_TEXT:Colorize(timeRemaining))
