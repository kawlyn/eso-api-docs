+++
title = "GetGuildHistoryMilestoneEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryMilestoneEventInfo

Retrieves information about a specific milestone event in a guild's history.

## Signature

```lua
GetGuildHistoryMilestoneEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| eventIndex | luaindex | The index of the event in the guild history list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | The unique ID of the event. |
| timestampS | integer53 | The timestamp of the event in seconds. |
| isRedacted | bool | Whether the event details are redacted. |
| eventType | [GuildHistoryMilestoneEvent] | The type of the milestone event. |

## Example

```lua
local guildId = 1
local eventIndex = 0
local eventId, timestampS, isRedacted, eventType = GetGuildHistoryMilestoneEventInfo(guildId, eventIndex)
