+++
title = "GetActivityFindReplacementNotificationInfo"
api_version = "101051"
category = "General"
+++

# GetActivityFindReplacementNotificationInfo

Returns the activity ID for which a replacement notification is pending.

## Signature

```lua
GetActivityFindReplacementNotificationInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer:nilable | The activity ID for which a replacement notification is pending. |

## Example

```lua
local activityId = GetActivityFindReplacementNotificationInfo()
if activityId then
    local activityName = GetActivityName(activityId)
end
