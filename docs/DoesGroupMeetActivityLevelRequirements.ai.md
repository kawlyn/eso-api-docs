+++
title = "DoesGroupMeetActivityLevelRequirements"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupMeetActivityLevelRequirements

Checks if the current group meets the level requirements for a specific activity.

## Signature

```lua
DoesGroupMeetActivityLevelRequirements(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| meetsLevelRequirements | bool | True if the group meets the level requirements, false otherwise. |

## Example

```lua
local meets = DoesGroupMeetActivityLevelRequirements(activityId)
