+++
title = "GetCollectibleNotificationInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleNotificationInfo

Retrieves the notification ID and collectible ID for a specific collectible notification index.

## Signature

```lua
GetCollectibleNotificationInfo(luaindex notificationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationIndex | luaindex | The index of the collectible notification to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationId | integer | The unique ID of the notification. |
| collectibleId | integer | The unique ID of the collectible. |

## Example

```lua
local notificationId, collectibleId = GetCollectibleNotificationInfo(1)
