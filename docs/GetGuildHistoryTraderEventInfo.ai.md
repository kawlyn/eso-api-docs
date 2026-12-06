+++
title = "GetGuildHistoryTraderEventInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryTraderEventInfo

Retrieves detailed information about a specific trading event in a guild's history.

## Signature

```lua
GetGuildHistoryTraderEventInfo(*integer* _guildId_, *luaindex* _eventIndex_)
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
| eventType | [GuildHistoryTraderEvent](#GuildHistoryTraderEvent) | The type of the trading event. |
| sellerDisplayName | string | The display name of the seller. |
| buyerDisplayName | string | The display name of the buyer. |
| itemLink | string | The item link of the traded item. |
| quantity | integer | The quantity of the item. |
| price | integer | The price of the item. |
| tax | integer | The tax amount. |

## Example

```lua
local guildId = 12345
local eventIndex = 0
local eventId, timestampS, isRedacted, eventType, sellerDisplayName, buyerDisplayName, itemLink, quantity, price, tax = GetGuildHistoryTraderEventInfo(guildId, eventIndex)
