+++
title = "GetGuildRankId"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankId

Returns the unique ID for a specific rank within a guild.

## Signature

```lua
GetGuildRankId(*integer* _guildId_, *luaindex* _rankIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| rankIndex | luaindex | The index of the rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankId | integer | The unique ID of the rank. |

## Example

```lua
local rankId = GetGuildRankId(guildId, rankIndex)
