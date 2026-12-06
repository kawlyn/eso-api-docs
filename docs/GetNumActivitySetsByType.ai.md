+++
title = "GetNumActivitySetsByType"
api_version = "101051"
category = "General"
+++

# GetNumActivitySetsByType

Returns the number of activity sets for a specified activity type.

## Signature

```lua
GetNumActivitySetsByType(*[LFGActivity|#LFGActivity]* _activity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | [LFGActivity|#LFGActivity] | The activity type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of activity sets for the specified activity type. |

## Example

```lua
for activityType = LFG_ACTIVITY_ITERATION_BEGIN, LFG_ACTIVITY_ITERATION_END do
    local numActivitySets = GetNumActivitySetsByType(activityType)
end
