+++
title = "GetNumTimedActivities"
api_version = "101051"
category = "General"
+++

# GetNumTimedActivities

Returns the number of timed activities available.

## Signature

```lua
GetNumTimedActivities()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTimedActivities | integer | The number of timed activities. |

## Example

```lua
local numActivities = GetNumTimedActivities(activityType)
