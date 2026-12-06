+++
title = "GetHeraldryGuildBankedMoney"
api_version = "101051"
category = "Guilds"
+++

# GetHeraldryGuildBankedMoney

Retrieves the amount of money currently in the guild bank available for heraldry costs.

## Signature

```lua
GetHeraldryGuildBankedMoney()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| money | integer:nilable | The amount of money in the guild bank available for heraldry costs, or nil if unavailable. |

## Example

```lua
local heraldryFunds = GetHeraldryGuildBankedMoney()
