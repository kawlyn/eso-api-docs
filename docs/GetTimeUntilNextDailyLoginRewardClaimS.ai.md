+++
title = "GetTimeUntilNextDailyLoginRewardClaimS"
api_version = "101051"
category = "General"
+++

# GetTimeUntilNextDailyLoginRewardClaimS

Returns the time in seconds until the next daily login reward can be claimed.

## Signature

```lua
GetTimeUntilNextDailyLoginRewardClaimS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeUntilNextRewardClaimS | integer | The time in seconds until the next daily login reward can be claimed. |

## Example

```lua
local timeRemaining = GetTimeUntilNextDailyLoginRewardClaimS()
local formattedTime = ZO_FormatTime(timeRemaining, TIME_FORMAT_STYLE_COLONS, TIME_FORMAT_PRECISION_TWELVE_HOUR_NO_SECONDS)
