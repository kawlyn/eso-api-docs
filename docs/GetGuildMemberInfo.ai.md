+++
title = "GetGuildMemberInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMemberInfo

Retrieves information about a specific guild member, including their name, note, rank, status, and time since logoff.

## Signature

```lua
GetGuildMemberInfo(integer guildId, luaindex memberIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| memberIndex | luaindex | The index of the member within the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The display name of the member. |
| note | string | The note associated with the member. |
| rankIndex | luaindex | The index of the member's rank. |
| playerStatus | [PlayerStatus|#PlayerStatus] | The current status of the player. |
| secsSinceLogoff | integer | The number of seconds since the player last logged off. |

## Example

```lua
local guildId = 1
local memberIndex = 1
local name, note, rankIndex, playerStatus, secsSinceLogoff = GetGuildMemberInfo(guildId, memberIndex)
if playerStatus ~= PLAYER_STATUS_OFFLINE then
    print(name)
end
