+++
title = "HasCraftBagAutoTransferNotification"
api_version = "101051"
category = "General"
+++

# HasCraftBagAutoTransferNotification

Checks if the player has an active notification for the auto-transfer of items to the crafting bag.

## Signature

```lua
HasCraftBagAutoTransferNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasTransferNotification | bool | Returns `true` if there is an active notification, otherwise `false`. |

## Example

```lua
if HasCraftBagAutoTransferNotification() then
    -- Handle the notification
end
