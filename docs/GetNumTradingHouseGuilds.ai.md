+++
title = "GetNumTradingHouseGuilds"
api_version = "101051"
category = "Guilds"
+++

# GetNumTradingHouseGuilds

Returns the number of guilds that have a trading house available.

## Signature

```lua
GetNumTradingHouseGuilds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuilds | integer | The number of guilds that have a trading house. |

## Example

```lua
if GetNumTradingHouseGuilds() > 1 then
    -- Logic to handle multiple guilds
end
