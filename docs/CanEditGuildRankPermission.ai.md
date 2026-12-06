+++
title = "CanEditGuildRankPermission"
api_version = "101051"
category = "Guilds"
+++

# CanEditGuildRankPermission

Checks whether a specific guild rank can be edited for a given permission.

## Signature

```lua
CanEditGuildRankPermission(*integer* _rankId_, *[GuildPermission|#GuildPermission]* _permission_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rankId | integer | The ID of the guild rank. |
| permission | [GuildPermission|#GuildPermission] | The permission to check for the rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPermission | bool | True if the rank can be edited for the permission, false otherwise. |

## Example

```lua
local rankId = 1
local permission = GUILD_PERMISSION_PERMISSION_EDIT
local canEdit = CanEditGuildRankPermission(rankId, permission)
