+++
title = "GetMarketProductUnlockNotificationProductId"
api_version = "101051"
category = "General"
+++

# GetMarketProductUnlockNotificationProductId

Retrieves the market product ID associated with a specific market product unlock notification index.

## Signature

```lua
GetMarketProductUnlockNotificationProductId(*luaindex* _notificationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationIndex | luaindex | The index of the market product unlock notification. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The market product ID associated with the notification. |

## Example

```lua
for i = 1, GetNumMarketProductUnlockNotifications() do
    local marketProductId = GetMarketProductUnlockNotificationProductId(i)
end
