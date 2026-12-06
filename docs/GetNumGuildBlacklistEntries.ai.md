+++
title = "GetNumGuildBlacklistEntries"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildBlacklistEntries

Returns the number of players currently on the specified guild's blacklist.

## Signature

```lua
GetNumGuildBlacklistEntries(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBlacklistEntries | integer | The number of entries in the guild blacklist. |

## Example

```lua
local numBlacklist = GetNumGuildBlacklistEntries(guildId)
if numBlacklist >= MAX_GUILD_BLACKLISTED_PLAYERS then
    -- Disable button or checkbox
end
