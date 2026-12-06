+++
title = "DoesPlayerMeetActivityLevelRequirements"
api_version = "101051"
category = "General"
+++

# DoesPlayerMeetActivityLevelRequirements

Checks if the player meets the level requirements for a specific activity.

## Signature

```lua
DoesPlayerMeetActivityLevelRequirements(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| meetsLevelRequirements | bool | True if the player meets the level requirements, false otherwise. |

## Example

```lua
local meetsRequirements = DoesPlayerMeetActivityLevelRequirements(activityId)
