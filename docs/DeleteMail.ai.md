+++
title = "DeleteMail"
api_version = "101051"
category = "General"
+++

# DeleteMail

Deletes a mail item from the player's inbox based on the provided mail ID.

## Signature

```lua
DeleteMail(*id64* _mailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail to delete. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if numAttachments > 0 or attachedMoney > 0 then
    DeleteMail(mailId)
end
