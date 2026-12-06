+++
title = "GetNumActiveGuildMailsForGuild"
api_version = "101051"
category = "Guilds"
+++

# GetNumActiveGuildMailsForGuild

Returns the number of active guild mails for a specific guild ID.

## Signature

```lua
GetNumActiveGuildMailsForGuild(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMails | integer | The number of active guild mails. |

## Example

```lua
local numActiveMails = GetNumActiveGuildMailsForGuild(self.guildId)
return numActiveMails < MAX_GUILD_MAIL_PER_GUILD, GetString("SI_GUILDMAILERRESULT", GUILD_MAIL_RESULT_TOO_MANY_GUILD_MAILERS)
