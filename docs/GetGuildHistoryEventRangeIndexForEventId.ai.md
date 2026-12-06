+++
title = "GetGuildHistoryEventRangeIndexForEventId"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventRangeIndexForEventId

Returns the range index for a specific guild history event based on the provided guild ID, category, and event ID.

## Signature

```lua
GetGuildHistoryEventRangeIndexForEventId(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *integer53* _eventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of the event. |
| eventId | integer53 | The ID of the event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rangeIndex | luaindex:nilable | The range index for the event, or nil if not found. |

## Example

No examples found in call sites.
