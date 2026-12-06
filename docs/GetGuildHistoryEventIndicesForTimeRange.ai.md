+++
title = "GetGuildHistoryEventIndicesForTimeRange"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventIndicesForTimeRange

Retrieves the index range for guild history events within a specified time window.

## Signature

```lua
GetGuildHistoryEventIndicesForTimeRange(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *integer53* _newestTimeS_, *integer53* _oldestTimeS_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | None |
| newestTimeS | integer53 | None |
| oldestTimeS | integer53 | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newestEventIndex | luaindex:nilable | None |
| oldestEventIndex | luaindex:nilable | None |

## Example

```lua
local newestIndex, oldestIndex = GetGuildHistoryEventIndicesForTimeRange(guildId, category, newestTimeS, oldestTimeS)
