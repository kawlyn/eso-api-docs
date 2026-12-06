+++
title = "RequestJumpToTimedActivityMenuAssistanceInfo"
api_version = "101051"
category = "Group & Instance"
+++

# RequestJumpToTimedActivityMenuAssistanceInfo

Requests jump-to-menu assistance information for a timed activity.

## Signature

```lua
RequestJumpToTimedActivityMenuAssistanceInfo(*integer* _timedActivityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timedActivityId | integer | The ID of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestJumpToTimedActivityMenuAssistanceInfo(self.activityId)
