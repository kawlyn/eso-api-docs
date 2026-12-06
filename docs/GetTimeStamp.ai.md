+++
title = "GetTimeStamp"
api_version = "101051"
category = "General"
+++

# GetTimeStamp

Returns the current game time as a timestamp.

## Signature

```lua
GetTimeStamp()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timestamp | integer53 | The current game time. |

## Example

```lua
local startTimestamp = 1000000
local timeRemaining = zo_max((startTimestamp / ZO_ONE_SECOND_IN_MILLISECONDS) - GetTimeStamp(), 0)
