+++
title = "DeclineGuildApplication"
api_version = "101051"
category = "Guilds"
+++

# DeclineGuildApplication

Declines a guild application and optionally adds the applicant to the blacklist, returning the result of the decline and the blacklist operation.

## Signature

```lua
DeclineGuildApplication(integer guildId, luaindex index, string declineMessage, bool blacklistApplicant, string blacklistMessage)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the application. |
| declineMessage | string | The message to send with the decline. |
| blacklistApplicant | bool | Whether to add the applicant to the blacklist. |
| blacklistMessage | string | The message to send with the blacklist action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| declinedResult | [GuildProcessApplicationResponse](#GuildProcessApplicationResponse) | The result of the application decline. |
| blacklistResult | [GuildBlacklistResponse](#GuildBlacklistResponse) | The result of the blacklist action. |

## Example

```lua
local guildId = 12345
local index = 1
local declineMessage = ""
local blacklistApplicant = true
local blacklistMessage = "Do not apply again."
local declinedResult, blacklistResult = DeclineGuildApplication(guildId, index, declineMessage, blacklistApplicant, blacklistMessage)
