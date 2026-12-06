+++
title = "GetGuildRankIconIndex"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankIconIndex

Returns the index of the icon texture associated with a specific guild rank.

## Signature

```lua
GetGuildRankIconIndex(integer guildId, luaindex rankIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| rankIndex | luaindex | The index of the rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | The index of the icon texture. |

## Example

```lua
local rankIconIndex = GetGuildRankIconIndex(guildId, rankIndex)
local rankText = zo_iconTextFormat(GetGuildRankSmallIcon(rankIconIndex), 32, 32, rankName)
