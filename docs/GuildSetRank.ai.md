+++
title = "GuildSetRank"
api_version = "101051"
category = "Guilds"
+++

# GuildSetRank

Sets the rank of a specific guild member within a guild.

## Signature

```lua
GuildSetRank(integer guildId, string displayName, luaindex rankIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the guild member. |
| rankIndex | luaindex | The index of the rank to assign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildSetRank(dialog.data.guildId, dialog.data.displayName, GUILD_MASTER_RANK)
