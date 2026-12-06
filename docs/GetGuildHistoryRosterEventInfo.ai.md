+++
title = "GetGuildHistoryRosterEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryRosterEventInfo

Retrieves information about a specific event in a guild's history roster.

## Signature

```lua
GetGuildHistoryRosterEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| eventIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | None |
| timestampS | integer53 | None |
| isRedacted | bool | None |
| eventType | [GuildHistoryRosterEvent|#GuildHistoryRosterEvent] | None |
| actingDisplayName | string | None |
| targetDisplayName | string | None |
| rankId | integer:nilable | None |

## Example

```lua
eventInfo.eventId, eventInfo.timestampS, eventInfo.isRedacted, eventInfo.eventType, eventInfo.actingDisplayName, eventInfo.targetDisplayName, eventInfo.rankId = GetGuildHistoryRosterEventInfo(guildId, self.eventIndex)
