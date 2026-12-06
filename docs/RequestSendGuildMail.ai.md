+++
title = "RequestSendGuildMail"
api_version = "101051"
category = "Guilds"
+++

# RequestSendGuildMail

Requests sending a guild mail message to a specific guild with a subject, message, and rank ID.

## Signature

```lua
RequestSendGuildMail(*integer* _guildId_, *string* _subject_, *string* _message_, *integer* _rankId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to send the mail to. |
| subject | string | The subject line of the mail. |
| message | string | The body content of the mail. |
| rankId | integer | The ID of the rank to send the mail to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rankIds = { 1, 2, 3 }
RequestSendGuildMail(self.guildId, subject, body, unpack(rankIds))
