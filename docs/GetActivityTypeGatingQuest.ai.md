+++
title = "GetActivityTypeGatingQuest"
api_version = "101051"
category = "General"
+++

# GetActivityTypeGatingQuest

Returns the quest ID required to unlock a specific LFG activity type.

## Signature

```lua
GetActivityTypeGatingQuest([LFGActivity|#LFGActivity] activity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity | The LFG activity type to check for a gating quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The integer ID of the quest required to unlock the activity, or 0 if no quest is required. |

## Example

```lua
local activityType = LFG_ACTIVITY_DUNGEON
local questId = GetActivityTypeGatingQuest(activityType)
if questId ~= 0 then
    print("Quest ID: " .. questId)
end
