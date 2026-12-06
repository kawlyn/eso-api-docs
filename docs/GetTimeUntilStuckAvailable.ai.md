+++
title = "GetTimeUntilStuckAvailable"
api_version = "101051"
category = "General"
+++

# GetTimeUntilStuckAvailable

Returns the number of milliseconds remaining until the stuck error feature can be used again.

## Signature

```lua
GetTimeUntilStuckAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| millisecondsUntilAvailable | integer | The time remaining in milliseconds until the stuck error feature can be used again. |

## Example

```lua
local cooldownRemainingText = ZO_FormatTimeMilliseconds(GetTimeUntilStuckAvailable(), TIME_FORMAT_STYLE_COLONS, TIME_FORMAT_PRECISION_TWELVE_HOUR)
