+++
title = "IsGuildRankGuildMaster"
api_version = "101051"
category = "Guilds"
+++

# IsGuildRankGuildMaster

Determines whether the specified rank is the guild master rank.

## Signature

```lua
IsGuildRankGuildMaster(integer guildId, luaindex rankIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| rankIndex | luaindex | The index of the rank to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGuildMaster | bool | True if the rank is the guild master rank, false otherwise. |

## Example

```lua
if not IsGuildRankGuildMaster(guildId, rankIndex) then
    -- Logic to allow dragging
end
