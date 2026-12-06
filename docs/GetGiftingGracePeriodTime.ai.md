+++
title = "GetGiftingGracePeriodTime"
api_version = "101051"
category = "General"
+++

# GetGiftingGracePeriodTime

Returns the time remaining in seconds for the gifting grace period.

## Signature

```lua
GetGiftingGracePeriodTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gracePeriodTime | integer | The time remaining in seconds for the gifting grace period. |

## Example

```lua
local timeLeftS = GetGiftingGracePeriodTime()
local timeLeftString = ZO_FormatTime(timeLeftS, TIME_FORMAT_STYLE_SHOW_LARGEST_TWO_UNITS, TIME_FORMAT_PRECISION_TWELVE_HOUR)
