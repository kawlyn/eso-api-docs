+++
title = "GetGuildHistoryAvAActivityEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryAvAActivityEventInfo

Retrieves detailed information about a specific Alliance vs. Alliance activity event from a guild's history.

## Signature

```lua
GetGuildHistoryAvAActivityEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| eventIndex | luaindex | The index of the event entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | The unique ID of the event. |
| timestampS | integer53 | The timestamp of the event in seconds. |
| isRedacted | bool | True if the event details are redacted. |
| eventType | [GuildHistoryAvAActivityEvent|#GuildHistoryAvAActivityEvent] | The type of the event. |
| displayName | string | The display name of the event. |
| keepId | integer | The ID of the keep involved. |
| campaignId | integer | The ID of the campaign involved. |

## Example

```lua
local eventId, timestampS, isRedacted, eventType, displayName, keepId, campaignId = GetGuildHistoryAvAActivityEventInfo(guildId, eventIndex)
