+++
title = "IsMailReturnable"
api_version = "101051"
category = "General"
+++

# IsMailReturnable

Checks whether a specific mail item can be returned to the sender.

## Signature

```lua
IsMailReturnable(*id64* _mailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier of the mail item to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReturnable | bool | `true` if the mail can be returned, otherwise `false`. |

## Example

```lua
if IsMailReturnable(mailId) then
    print("Mail is returnable")
end
