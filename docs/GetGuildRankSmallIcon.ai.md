+++
title = "GetGuildRankSmallIcon"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankSmallIcon

Retrieves the small icon texture name for a specific guild rank index.

## Signature

```lua
GetGuildRankSmallIcon(luaindex iconIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | The index of the guild rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name of the small icon for the specified rank. |

## Example

```lua
local icon = GetGuildRankSmallIcon(rankIndex)
