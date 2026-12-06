+++
title = "GetActivityAverageRoleTime"
api_version = "101051"
category = "General"
+++

# GetActivityAverageRoleTime

Returns the average time in seconds for a specific role in a given activity, along with a boolean indicating if data is available.

## Signature

```lua
GetActivityAverageRoleTime(activityId, role)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |
| role | [LFGRole|#LFGRole] | The role to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasData | bool | True if data is available for the given activity and role. |
| timeSeconds | integer | The average time in seconds for the role in the activity. |

## Example

```lua
local dataFound, averageTime = GetActivityAverageRoleTime(activityId, role)
if dataFound then
    print("Average time: " .. averageTime)
end
