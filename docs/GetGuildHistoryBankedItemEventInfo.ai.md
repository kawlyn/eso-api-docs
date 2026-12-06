+++
title = "GetGuildHistoryBankedItemEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryBankedItemEventInfo

Retrieves detailed information about a specific banked item event in a guild's history.

## Signature

```lua
GetGuildHistoryBankedItemEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| eventIndex | luaindex | The index of the event in the guild history. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | The unique ID of the event. |
| timestampS | integer53 | The timestamp of the event in seconds. |
| isRedacted | bool | Whether the event details are redacted. |
| eventType | [GuildHistoryBankedItemEvent|#GuildHistoryBankedItemEvent] | The type of the event. |
| displayName | string | The display name of the item or event. |
| itemLink | string | The item link associated with the event. |
| quantity | integer | The quantity of the item. |

## Example

```lua
local eventInfo = {}
eventInfo.eventId, eventInfo.timestampS, eventInfo.isRedacted, eventInfo.eventType, eventInfo.displayName, eventInfo.itemLink, eventInfo.quantity = GetGuildHistoryBankedItemEventInfo(guildId, eventIndex)
