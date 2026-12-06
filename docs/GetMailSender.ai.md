+++
title = "GetMailSender"
api_version = "101051"
category = "General"
+++

# GetMailSender

Retrieves the display name and character name of the sender for a specific mail ID.

## Signature

```lua
GetMailSender(id64 mailId)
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

## Example

```lua
local senderDisplayName, senderCharacterName = GetMailSender(mailId)
