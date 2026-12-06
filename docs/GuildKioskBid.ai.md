+++
title = "GuildKioskBid"
api_version = "101051"
category = "Guilds"
+++

# GuildKioskBid

Submits a bid for a guild kiosk.

## Signature

```lua
GuildKioskBid(*integer* _guildId_, *integer* _bidAmount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild participating in the bid. |
| bidAmount | integer | The amount of gold to bid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
local bidAmount = 5000
GuildKioskBid(guildId, bidAmount)
