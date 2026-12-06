+++
title = "GuildPromote"
api_version = "101051"
category = "Guilds"
+++

# GuildPromote

Promotes a guild member by their display name within a specific guild.

## Signature

```lua
GuildPromote(*integer* _guildId_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the player to promote. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
local displayName = "PlayerName"
GuildPromote(guildId, displayName)
PlaySound(SOUNDS.GUILD_ROSTER_PROMOTE)
