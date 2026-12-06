+++
title = "ReturnMail"
api_version = "101051"
category = "General"
+++

# ReturnMail

Returns a mail item to the sender.

## Signature

```lua
ReturnMail(*id64* _mailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local mailId = self:GetActiveMailId()
if mailId then
    ReturnMail(mailId)
end
