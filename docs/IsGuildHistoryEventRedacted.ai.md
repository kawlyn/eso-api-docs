+++
title = "IsGuildHistoryEventRedacted"
api_version = "101051"
category = "Guilds"
+++

# IsGuildHistoryEventRedacted

Checks whether a specific guild history event is redacted based on the provided guild ID, category, and event index.

## Signature

```lua
IsGuildHistoryEventRedacted(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | None |
| eventIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRedacted | bool | None |

## Example

```lua
local guildId = 12345
local category = GUILD_HISTORY_EVENT_CATEGORY_GUILD_CHAT
local eventIndex = 0
local isRedacted = IsGuildHistoryEventRedacted(guildId, category, eventIndex)
