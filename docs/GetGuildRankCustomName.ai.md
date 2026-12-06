+++
title = "GetGuildRankCustomName"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankCustomName

Retrieves the custom name assigned to a specific guild rank, or an empty string if no custom name is set.

## Signature

```lua
GetGuildRankCustomName(*integer* _guildId_, *luaindex* _rankIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| rankIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankName | string | The custom name of the guild rank, or an empty string if no custom name is set. |

## Example

```lua
local customName = GetGuildRankCustomName(guildId, rankIndex)
if customName ~= "" then
    return customName
else
    return GetDefaultGuildRankName(guildId, rankIndex)
end
