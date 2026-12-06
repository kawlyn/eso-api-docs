+++
title = "GetGuildRankIndex"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankIndex

Converts a rank ID to its index within a guild's rank list.

## Signature

```lua
GetGuildRankIndex(*integer* _guildId_, *integer* _rankId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| rankId | integer | The ID of the rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankIndex | luaindex:nilable | The index of the rank, or nil if the rank does not exist. |

## Example

```lua
local rankIndex = GetGuildRankIndex(guildId, rankId)
if rankIndex then
    local rankName = GetFinalGuildRankName(guildId, rankIndex)
end
