+++
title = "GetTimedActivityTypeResetTimeS"
api_version = "101051"
category = "General"
+++

# GetTimedActivityTypeResetTimeS

Returns the timestamp in seconds when a specific timed activity type resets.

## Signature

```lua
GetTimedActivityTypeResetTimeS(*[TimedActivityType|#TimedActivityType]* _activityType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityType | TimedActivityType | The type of timed activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resetTimeS | integer53 | The timestamp in seconds when the activity resets. |

## Example

```lua
local endTimeS = GetTimedActivityTypeResetTimeS(timedActivityType)
local remainingTime = zo_max(0, endTimeS - GetTimeStamp())
