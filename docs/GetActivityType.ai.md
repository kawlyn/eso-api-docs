+++
title = "GetActivityType"
api_version = "101051"
category = "General"
+++

# GetActivityType

Returns the type of an activity given its ID.

## Signature

```lua
GetActivityType(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity | The type of the specified activity. |

## Example

```lua
if location:GetActivityType() == LFG_ACTIVITY_TRIBUTE_COMPETITIVE then
    -- Handle specific activity type
end
