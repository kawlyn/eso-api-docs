+++
title = "GetGuildPermissionRequisite"
api_version = "101051"
category = "Guilds"
+++

# GetGuildPermissionRequisite

Retrieves the specific permission required for a given permission at a specified index.

## Signature

```lua
GetGuildPermissionRequisite(*[GuildPermission|#GuildPermission]* _permission_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| permission | GuildPermission | The permission to check for requisites. |
| index | luaindex | The index of the requisite permission to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requisitePermission | GuildPermission | The permission required by the specified permission at the given index. |

## Example

```lua
local requisitePermission = GetGuildPermissionRequisite(dependencyPermission, i)
