+++
title = "GetCurrentLFGActivityId"
api_version = "101051"
category = "General"
+++

# GetCurrentLFGActivityId

Returns the ID of the currently selected LFG activity.

## Signature

```lua
GetCurrentLFGActivityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the currently selected LFG activity. |

## Example

```lua
local activityId = GetCurrentLFGActivityId()
if activityId > 0 then
    return GetActivityTypeAndIndex(activityId)
end
