+++
title = "HasAllianceLockPendingNotification"
api_version = "101051"
category = "General"
+++

# HasAllianceLockPendingNotification

Checks if there is a pending notification regarding an alliance lock.

## Signature

```lua
HasAllianceLockPendingNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasNotification | bool | True if a pending alliance lock notification exists. |

## Example

```lua
if HasAllianceLockPendingNotification() then
    OnCampaignLockPending(NO_EVENT_CODE, GetAllianceLockPendingNotificationInfo())
end
