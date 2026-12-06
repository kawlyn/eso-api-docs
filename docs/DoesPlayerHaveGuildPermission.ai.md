+++
title = "DoesPlayerHaveGuildPermission"
api_version = "101051"
category = "Guilds"
+++

# DoesPlayerHaveGuildPermission

Checks if the player has a specific permission for a given guild.

## Signature

```lua
DoesPlayerHaveGuildPermission(*integer* _guildId_, *[GuildPermission|#GuildPermission]* _permission_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| permission | [GuildPermission|#GuildPermission] | The permission to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPermission | bool | True if the player has the permission, false otherwise. |

## Example

```lua
local guildId = 12345
local hasPermission = DoesPlayerHaveGuildPermission(guildId, GUILD_PERMISSION_INVITE)
