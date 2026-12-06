+++
title = "GetNumActivitiesByType"
api_version = "101051"
category = "General"
+++

# GetNumActivitiesByType

Returns the number of activities for a specified LFG activity type.

## Signature

```lua
GetNumActivitiesByType(*[LFGActivity|#LFGActivity]* _activity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity|#LFGActivity | The LFG activity type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of activities for the specified activity type. |

## Example

```lua
for activityType = LFG_ACTIVITY_ITERATION_BEGIN, LFG_ACTIVITY_ITERATION_END do
    local numActivities = GetNumActivitiesByType(activityType)
end
