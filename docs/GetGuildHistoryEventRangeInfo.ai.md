+++
title = "GetGuildHistoryEventRangeInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventRangeInfo

Returns the time range and event IDs for a specific guild history category and range index.

## Signature

```lua
GetGuildHistoryEventRangeInfo(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *luaindex* _rangeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of guild history events. |
| rangeIndex | luaindex | The index of the range to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newestTimeS | integer53 | The timestamp of the newest event in the range. |
| oldestTimeS | integer53 | The timestamp of the oldest event in the range. |
| newestEventId | integer53 | The ID of the newest event in the range. |
| oldestEventId | integer53 | The ID of the oldest event in the range. |

## Example

No examples found in call sites.
