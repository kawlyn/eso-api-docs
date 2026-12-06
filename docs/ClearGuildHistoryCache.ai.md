+++
title = "ClearGuildHistoryCache"
api_version = "101051"
category = "Guilds"
+++

# ClearGuildHistoryCache

Clears the guild history cache for a specified guild, category, and time period.

## Signature

```lua
bool ClearGuildHistoryCache(integer guildId, [GuildHistoryEventCategory|#GuildHistoryEventCategory]:nilable category, integer keepResultsFromLastNumSeconds)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory]:nilable | The category of guild history events to clear. Can be nil. |
| keepResultsFromLastNumSeconds | integer | The number of seconds to keep recent results from being cleared. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | Returns true if the cache was successfully cleared, false otherwise. |

## Example

No examples found in call sites.
