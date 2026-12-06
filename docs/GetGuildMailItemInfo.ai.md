+++
title = "GetGuildMailItemInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMailItemInfo

Retrieves information about a specific guild mail item, including the guild ID, subject, body, expiration time, and sender name.

## Signature

```lua
GetGuildMailItemInfo(guildMailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildMailId | id64 | The ID of the guild mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild associated with the mail. |
| subject | string | The subject line of the mail. |
| body | string | The body text of the mail. |
| expiresInDays | integer | The number of days until the mail expires. |
| expiresInSeconds | integer | The number of seconds until the mail expires. |
| secsSinceReceived | integer | The number of seconds since the mail was received. |
| sender | string | The display name of the sender. |

## Example

```lua
local guildId, subject, body, expiresInDays, expiresInSeconds, secsSinceReceived, senderDisplayName = GetGuildMailItemInfo(mailId)
dataTable.mailId = mailId
dataTable.subject = subject
dataTable.body = body
dataTable.guildId = guildId
