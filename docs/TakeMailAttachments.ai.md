+++
title = "TakeMailAttachments"
api_version = "101051"
category = "General"
+++

# TakeMailAttachments

Takes attachments from a specified mail item and optionally deletes the mail.

## Signature

```lua
TakeMailAttachments(*id64* _mailId_, *bool* _deleteOnClaim_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail item. |
| deleteOnClaim | bool | Whether to delete the mail after taking attachments. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local deleteOnClaim = MAIL_MANAGER:ShouldDeleteOnClaim()
TakeMailAttachments(mailId, deleteOnClaim)
