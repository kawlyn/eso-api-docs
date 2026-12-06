+++
title = "HasUnreadMail"
api_version = "101051"
category = "General"
+++

# HasUnreadMail

Checks if the player has unread mail.

## Signature

```lua
HasUnreadMail()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unread | bool | True if the player has unread mail, false otherwise. |

## Example

```lua
if HasUnreadMail() then
    print("You have unread mail.")
end
