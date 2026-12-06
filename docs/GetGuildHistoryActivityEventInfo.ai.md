+++
title = "GetGuildHistoryActivityEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryActivityEventInfo

Retrieves detailed information about a specific activity event from a guild's history.

## Signature

```lua
GetGuildHistoryActivityEventInfo(integer guildId, luaindex eventIndex)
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
| isRedacted | bool | A boolean indicating if the event details are redacted. |
| eventType | [GuildHistoryActivityEvent|#GuildHistoryActivityEvent] | The type of the activity event. |
| displayName | string | The display name of the event. |

## Example

```lua
local guildId = 1
local eventIndex = 0
local eventId, timestampS, isRedacted, eventType, displayName = GetGuildHistoryActivityEventInfo(guildId, eventIndex)
