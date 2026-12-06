+++
title = "GetLFGReadyCheckNotificationInfo"
api_version = "101051"
category = "General"
+++

# GetLFGReadyCheckNotificationInfo

Retrieves information about the current LFG ready check notification, including the activity type, player role, and time remaining.

## Signature

```lua
GetLFGReadyCheckNotificationInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityType | LFGActivity | None |
| playerRole | LFGRole | None |
| timeRemainingSeconds | integer | None |

## Example

```lua
if HasLFGReadyCheckNotification() then
    local activityType, role, timeRemainingSeconds = GetLFGReadyCheckNotificationInfo()
end
