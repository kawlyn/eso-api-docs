+++
title = "RemoveCollectibleNotification"
api_version = "101051"
category = "Collectibles"
+++

# RemoveCollectibleNotification

Removes a notification associated with a collectible by its ID.

## Signature

```lua
RemoveCollectibleNotification(*integer* _notificationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationId | integer | The ID of the notification to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local notificationId = data:GetNotificationId()
RemoveCollectibleNotification(notificationId)
