+++
title = "GetUnitHidingEndTime"
api_version = "101051"
category = "General"
+++

# GetUnitHidingEndTime

Returns the time in seconds when the unit stops hiding.

## Signature

```lua
GetUnitHidingEndTime(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endTime | number | The time in seconds when the hiding state ends. |

## Example

```lua
local currentTime = GetFrameTimeSeconds()
local hidingEndTime = GetUnitHidingEndTime("player")
local hidingTimeRemaining = zo_max(zo_ceil(hidingEndTime - currentTime), 0)
