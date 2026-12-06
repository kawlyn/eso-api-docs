+++
title = "GetNumCollectibleNotifications"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectibleNotifications

Returns the number of collectible notifications currently available.

## Signature

```lua
GetNumCollectibleNotifications()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | Returns the number of collectible notifications currently available. |

## Example

```lua
for index = 1, GetNumCollectibleNotifications() do
    local notificationId, collectibleId = GetCollectibleNotificationInfo(index)
end
