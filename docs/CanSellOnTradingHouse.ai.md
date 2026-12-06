+++
title = "CanSellOnTradingHouse"
api_version = "101051"
category = "General"
+++

# CanSellOnTradingHouse

Determines if the player is allowed to sell items in the trading house for a specific guild.

## Signature

```lua
CanSellOnTradingHouse(guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canSell | bool | True if the player can sell items, false otherwise. |

## Example

```lua
local guildId = GetSelectedTradingHouseGuildId()
local canSell = CanSellOnTradingHouse(guildId)
if canSell then
    -- Logic to enable selling
end
