+++
title = "GetTimeUntilNextDailyLoginMonthS"
api_version = "101051"
category = "General"
+++

# GetTimeUntilNextDailyLoginMonthS

Returns the time remaining until the next daily login month resets. Returns 0 if the next month is immediate or if the next claim is sooner.

## Signature

```lua
GetTimeUntilNextDailyLoginMonthS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeUntilNextMonthS | integer | Time remaining until the next daily login month resets. Returns 0 if the next month is immediate or if the next claim is sooner. |

## Example

```lua
local timeRemaining = GetTimeUntilNextDailyLoginMonthS()
local countDownText = ZO_FormatTime(timeRemaining, TIME_FORMAT_STYLE_COLONS, TIME_FORMAT_PRECISION_TWELVE_HOUR_NO_SECONDS)
