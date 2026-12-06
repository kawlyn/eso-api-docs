+++
title = "GetNumMarketProductUnlockNotifications"
api_version = "101051"
category = "General"
+++

# GetNumMarketProductUnlockNotifications

Returns the number of market product unlock notifications currently available.

## Signature

```lua
GetNumMarketProductUnlockNotifications()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNotifications | integer | The number of market product unlock notifications. |

## Example

```lua
local count = GetNumMarketProductUnlockNotifications()
for i = 1, count do
    local marketProductId = GetMarketProductUnlockNotificationProductId(i)
end
