+++
title = "GetOldestGuildHistoryEventIndexForUpToDateEventsWithoutGaps"
api_version = "101051"
category = "Guilds"
+++

# GetOldestGuildHistoryEventIndexForUpToDateEventsWithoutGaps

Returns the index of the oldest guild history event for a specific category, provided the events are up-to-date and have no gaps.

## Signature

```lua
GetOldestGuildHistoryEventIndexForUpToDateEventsWithoutGaps(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of guild history events to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| oldestEventIndex | luaindex:nilable | The index of the oldest event, or nil if no such event exists. |

## Example

```lua
local index = GetOldestGuildHistoryEventIndexForUpToDateEventsWithoutGaps(12345, GUILD_HISTORY_EVENT_CATEGORY_GUILD_CHAT)
