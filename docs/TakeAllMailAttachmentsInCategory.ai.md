+++
title = "TakeAllMailAttachmentsInCategory"
api_version = "101051"
category = "General"
+++

# TakeAllMailAttachmentsInCategory

Takes all attachments from the specified mail category.

## Signature

```lua
TakeAllMailAttachmentsInCategory([MailCategory|#MailCategory] category, bool deleteOnClaim)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [MailCategory|#MailCategory] | The mail category to take attachments from. |
| deleteOnClaim | bool | If true, deletes the mail after claiming attachments. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TakeAllMailAttachmentsInCategory(MAIL_CATEGORY_INBOX, true)
