+++
title = "GetNumMailItemsByCategory"
api_version = "101051"
category = "General"
+++

# GetNumMailItemsByCategory

Returns the number of mail items in the specified mail category.

## Signature

```lua
GetNumMailItemsByCategory([MailCategory|#MailCategory] category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [MailCategory|#MailCategory] | The specific mail category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMail | integer | The number of mail items in the specified category. |

## Example

```lua
local numItems = GetNumMailItemsByCategory(MAIL_CATEGORY_INBOX)
