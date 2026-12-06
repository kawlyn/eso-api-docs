+++
title = "GetGuildHistoryBankedCurrencyEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryBankedCurrencyEventInfo

Retrieves detailed information about a specific banked currency event in a guild history.

## Signature

```lua
GetGuildHistoryBankedCurrencyEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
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
| isRedacted | bool | Whether the event details are redacted. |
| eventType | GuildHistoryBankedCurrencyEvent | The type of the event. |
| displayName | string | The display name of the event. |
| currencyType | CurrencyType | The type of currency involved. |
| amount | integer | The amount of currency. |
| kioskName | string | The name of the kiosk. |

## Example

```lua
local guildId = 1
local eventIndex = 0
local eventId, timestampS, isRedacted, eventType, displayName, currencyType, amount, kioskName = GetGuildHistoryBankedCurrencyEventInfo(guildId, eventIndex)
