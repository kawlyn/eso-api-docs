+++
title = "DoesGuildRankHavePermission"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildRankHavePermission

Checks whether a specific guild rank has a specific permission.

## Signature

```lua
DoesGuildRankHavePermission(*integer* _guildId_, *luaindex* _rankIndex_, *[GuildPermission|#GuildPermission]* _permission_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| rankIndex | luaindex | The index of the rank. |
| permission | [GuildPermission|#GuildPermission] | The permission to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPermission | bool | True if the rank has the permission, false otherwise. |

## Example

```lua
local hasPermission = DoesGuildRankHavePermission(guildId, rankIndex, permission)
