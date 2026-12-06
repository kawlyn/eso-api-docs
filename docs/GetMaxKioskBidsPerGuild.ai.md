+++
title = "GetMaxKioskBidsPerGuild"
api_version = "101051"
category = "Guilds"
+++

# GetMaxKioskBidsPerGuild

Returns the maximum number of bids a guild can have at a kiosk.

## Signature

```lua
GetMaxKioskBidsPerGuild()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxBidsPerGuild | integer | Returns the maximum number of bids a guild can have at a kiosk. |

## Example

```lua
local maxBids = GetMaxKioskBidsPerGuild()
local weeklyBidsAmount = ZO_FormatFraction(GetNumGuildKioskActiveBids(self.guildId), GetMaxKioskBidsPerGuild())
