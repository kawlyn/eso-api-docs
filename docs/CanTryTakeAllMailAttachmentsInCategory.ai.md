+++
title = "CanTryTakeAllMailAttachmentsInCategory"
api_version = "101051"
category = "General"
+++

# CanTryTakeAllMailAttachmentsInCategory

Determines whether the player can take all attachments from a specific mail category based on the delete-on-claim setting.

## Signature

```lua
CanTryTakeAllMailAttachmentsInCategory(*[MailCategory|#MailCategory]* _category_, *bool* _deleteOnClaim_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [MailCategory|#MailCategory] | The mail category to check. |
| deleteOnClaim | bool | Whether to delete the mail upon claiming attachments. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canTakeAttachments | bool | True if attachments can be taken, false otherwise. |

## Example

```lua
local canTake = CanTryTakeAllMailAttachmentsInCategory(MailCategory.Crafting, true)
