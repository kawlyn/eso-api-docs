+++
title = "GetMailFlags"
api_version = "101051"
category = "General"
+++

# GetMailFlags

Returns boolean flags indicating the status and origin of a specific mail item.

## Signature

```lua
GetMailFlags(id64 mailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier of the mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unread | bool | Indicates if the mail is unread. |
| returned | bool | Indicates if the mail has been returned. |
| fromSystem | bool | Indicates if the mail was sent by the game system. |
| fromCustomerService | bool | Indicates if the mail was sent by customer service. |

## Example

```lua
local _, _, fromSystem, fromCustomerService = GetMailFlags(mailId)
if not fromSystem and not fromCustomerService then
    -- Handle normal mail
end
