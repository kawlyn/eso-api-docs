+++
title = "SelectTradingHouseGuildId"
api_version = "101051"
category = "Guilds"
+++

# SelectTradingHouseGuildId

Selects a specific guild for the trading house interface.

## Signature

```lua
SelectTradingHouseGuildId(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to select for the trading house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | Indicates whether the selection was successful. |

## Example

```lua
local selectedGuild = GetSelectedTradingHouseGuildId()
if not selectedGuild then
    SelectTradingHouseGuildId(GetGuildId(1))
end
