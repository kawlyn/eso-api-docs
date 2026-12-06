+++
title = "GuildKioskPurchase"
api_version = "101051"
category = "Guilds"
+++

# GuildKioskPurchase

Purchases a kiosk for the specified guild.

## Signature

```lua
GuildKioskPurchase(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to purchase the kiosk for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
GuildKioskPurchase(guildId)
