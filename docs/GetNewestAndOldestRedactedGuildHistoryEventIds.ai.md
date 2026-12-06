+++
title = "GetNewestAndOldestRedactedGuildHistoryEventIds"
api_version = "101051"
category = "Guilds"
+++

# GetNewestAndOldestRedactedGuildHistoryEventIds

Retrieves the IDs of the newest and oldest redacted events for a specific guild and category.

## Signature

```lua
GetNewestAndOldestRedactedGuildHistoryEventIds(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of events to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newestRedactedEventId | integer53:nilable | The ID of the newest redacted event, or nil if none exist. |
| oldestRedactedEventId | integer53:nilable | The ID of the oldest redacted event, or nil if none exist. |

## Example

```lua
local guildId = 12345
local category = GUILD_HISTORY_EVENT_CATEGORY_TRADE
local newestRedactedEventId, oldestRedactedEventId = GetNewestAndOldestRedactedGuildHistoryEventIds(guildId, category)
