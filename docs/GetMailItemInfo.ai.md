+++
title = "GetMailItemInfo"
api_version = "101051"
category = "General"
+++

# GetMailItemInfo

Returns detailed information about a specific mail item, including sender details, subject, status, and attachment information.

## Signature

```lua
GetMailItemInfo(id64 mailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier of the mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| senderDisplayName | string | The display name of the mail sender. |
| senderCharacterName | string | The character name of the mail sender. |
| subject | string | The subject line of the mail. |
| icon | textureName | The icon representing the first attached item. |
| unread | bool | True if the mail has not been read. |
| fromSystem | bool | True if the mail was sent by the game system. |
| fromCustomerService | bool | True if the mail was sent by customer service. |
| returned | bool | True if the mail was returned to the sender. |
| numAttachments | integer | The number of attached items. |
| attachedMoney | integer | The amount of gold attached to the mail. |
| codAmount | integer | The amount of gold required to be paid upon delivery. |
| expiresInDays | integer:nilable | The number of days until the mail expires, or nil if it does not expire. |
| secsSinceReceived | integer | The number of seconds since the mail was received. |
| category | MailCategory | The category of the mail. |

## Example

```lua
local senderDisplayName, senderCharacterName, subject, firstItemIcon, unread, fromSystem, fromCS, returned, numAttachments, attachedMoney, codAmount, expiresInDays, secsSinceReceived, category = GetMailItemInfo(mailId)
