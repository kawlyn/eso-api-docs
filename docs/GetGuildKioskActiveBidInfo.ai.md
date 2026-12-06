+++
title = "GetGuildKioskActiveBidInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildKioskActiveBidInfo

Retrieves information about an active bid on a guild kiosk.

## Signature

```lua
GetGuildKioskActiveBidInfo(*integer* _guildId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the bid to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeSinceBidS | integer | The time since the bid was placed. |
| bidAmount | integer | The amount of gold bid. |
| kioskName | string | The name of the kiosk. |
| bidderDisplayName | string | The display name of the bidder. |

## Example

```lua
local timeSinceBidS, bidAmount, kioskName, bidderDisplayName = GetGuildKioskActiveBidInfo(self.guildId, i)
