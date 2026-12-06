+++
title = "CreateGuildHistoryRequest"
api_version = "101051"
category = "Guilds"
+++

# CreateGuildHistoryRequest

Creates a request for guild history data and returns a unique request ID.

## Signature

```lua
CreateGuildHistoryRequest(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_, *integer53* _newestTimeS_, *integer53* _oldestTimeS_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of events to request. |
| newestTimeS | integer53 | The newest timestamp in seconds. |
| oldestTimeS | integer53 | The oldest timestamp in seconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | The unique ID of the created request. |

## Example

```lua
local requestId = CreateGuildHistoryRequest(guildId, eventCategory, newestTimeS, oldestTimeS)
