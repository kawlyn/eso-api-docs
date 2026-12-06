+++
title = "GetNumGuildHistoryEvents"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildHistoryEvents

Returns the number of events for a specific guild and category.

## Signature

```lua
GetNumGuildHistoryEvents(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of events to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numEvents | integer | The number of events. |

## Example

```lua
local guildId = 12345
local category = GUILD_HISTORY_EVENT_CATEGORY_ALL
local numEvents = GetNumGuildHistoryEvents(guildId, category)
