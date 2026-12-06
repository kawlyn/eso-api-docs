+++
title = "GetCurrentTradingHouseGuildDetails"
api_version = "101051"
category = "Guilds"
+++

# GetCurrentTradingHouseGuildDetails

Returns the ID, name, and alliance of the guild associated with the current trading house.

## Signature

```lua
GetCurrentTradingHouseGuildDetails()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the trading house guild. |
| guildName | string | The name of the trading house guild. |
| guildAlliance | [Alliance|#Alliance] | The alliance of the trading house guild. |

## Example

```lua
local _, guildName = GetCurrentTradingHouseGuildDetails()
if guildName ~= "" then
    self.titleLabel:SetText(guildName)
end
