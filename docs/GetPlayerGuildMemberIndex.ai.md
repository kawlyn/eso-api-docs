+++
title = "GetPlayerGuildMemberIndex"
api_version = "101051"
category = "Guilds"
+++

# GetPlayerGuildMemberIndex

Returns the index of the player within the specified guild's member list.

## Signature

```lua
GetPlayerGuildMemberIndex(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| memberIndex | luaindex | The index of the player within the guild member list. |

## Example

```lua
local playerIndex = GetPlayerGuildMemberIndex(playerGuildId)
local _, _, rankIndex, _, _ = GetGuildMemberInfo(playerGuildId, playerIndex)
