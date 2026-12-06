+++
title = "GetGuildIndex"
api_version = "101051"
category = "Guilds"
+++

# GetGuildIndex

Returns the index of a guild given its ID.

## Signature

```lua
GetGuildIndex(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildIndex | luaindex:nilable | The index of the guild, or nil if the guild is not found. |

## Example

```lua
local guildIndex = GetGuildIndex(guildId)
if guildIndex then
    dataTable.chatCategory = GUILD_CHAT_CATEGORIES[guildIndex]
end
