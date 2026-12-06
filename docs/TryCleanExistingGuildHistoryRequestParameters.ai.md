+++
title = "TryCleanExistingGuildHistoryRequestParameters"
api_version = "101051"
category = "Guilds"
+++

# TryCleanExistingGuildHistoryRequestParameters

Cleans existing guild history request parameters and returns the request ID.

## Signature

```lua
TryCleanExistingGuildHistoryRequestParameters(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *integer53* _newestTimeS_, *integer53* _oldestTimeS_)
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
| requestId | integer | None |

## Example

```lua
TryCleanExistingGuildHistoryRequestParameters(guildId, eventCategory)
