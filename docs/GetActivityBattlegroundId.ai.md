+++
title = "GetActivityBattlegroundId"
api_version = "101051"
category = "General"
+++

# GetActivityBattlegroundId

Retrieves the battleground ID associated with a specific LFG activity ID.

## Signature

```lua
GetActivityBattlegroundId(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground associated with the activity. |

## Example

```lua
local battlegroundId = GetActivityBattlegroundId(activityId)
