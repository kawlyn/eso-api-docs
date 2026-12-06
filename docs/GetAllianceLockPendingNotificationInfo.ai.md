+++
title = "GetAllianceLockPendingNotificationInfo"
api_version = "101051"
category = "General"
+++

# GetAllianceLockPendingNotificationInfo

Retrieves information regarding a pending alliance lock notification.

## Signature

```lua
GetAllianceLockPendingNotificationInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer:nilable | The campaign ID associated with the pending notification. |
| alliance | [Alliance|#Alliance]:nilable | The alliance associated with the pending notification. |
| timeLeftS | integer:nilable | The time remaining in seconds for the pending notification. |

## Example

```lua
if HasAllianceLockPendingNotification() then
    OnCampaignLockPending(NO_EVENT_CODE, GetAllianceLockPendingNotificationInfo())
end
