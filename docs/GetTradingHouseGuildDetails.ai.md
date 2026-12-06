+++
title = "GetTradingHouseGuildDetails"
api_version = "101051"
category = "Guilds"
+++

# GetTradingHouseGuildDetails

Returns the ID, name, and alliance of a guild participating in the trading house for a given index.

## Signature

```lua
GetTradingHouseGuildDetails(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the guild in the trading house list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The unique ID of the guild. |
| guildName | string | The name of the guild. |
| guildAlliance | [Alliance|#Alliance] | The alliance of the guild. |

## Example

No examples found in call sites.
