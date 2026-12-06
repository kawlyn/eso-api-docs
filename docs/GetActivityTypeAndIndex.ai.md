+++
title = "GetActivityTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetActivityTypeAndIndex

Returns the type and index of an LFG activity based on the provided activity ID.

## Signature

```lua
GetActivityTypeAndIndex(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity | The type of the activity. |
| index | luaindex | The index of the activity. |

## Example

```lua
local activityId = GetCurrentLFGActivityId()
if activityId > 0 then
    local activity, index = GetActivityTypeAndIndex(activityId)
end
