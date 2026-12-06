+++
title = "GetSelectedTradingHouseGuildId"
api_version = "101051"
category = "Guilds"
+++

# GetSelectedTradingHouseGuildId

Returns the ID of the guild currently selected for the trading house interface.

## Signature

```lua
GetSelectedTradingHouseGuildId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer:nilable | The ID of the selected trading house guild, or nil if none is selected. |

## Example

```lua
local selectedGuild = GetSelectedTradingHouseGuildId()
if not selectedGuild then
    SelectTradingHouseGuildId(GetGuildId(1))
end
