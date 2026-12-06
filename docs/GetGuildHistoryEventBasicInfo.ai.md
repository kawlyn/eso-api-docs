+++
title = "GetGuildHistoryEventBasicInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventBasicInfo

Retrieves basic information about a specific guild history event.

## Signature

```lua
GetGuildHistoryEventBasicInfo(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of the event. |
| eventIndex | luaindex | The index of the event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | The ID of the event. |
| timestamp | integer53 | The timestamp of the event. |
| isRedacted | bool | True if the event is redacted. |
| eventType | integer | The type of the event. |

## Example

```lua
local guildId = 1
local category = GUILD_HISTORY_EVENT_CATEGORY_ALL
local eventIndex = 1
local _, _, isRedacted, eventType = GetGuildHistoryEventBasicInfo(guildId, category, eventIndex)
