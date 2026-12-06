+++
title = "GetCurrencyCostToUpgradeTamrielTome"
api_version = "101051"
category = "General"
+++

# GetCurrencyCostToUpgradeTamrielTome

Returns the cost in currency tokens required to upgrade a Tamriel Tome.

## Signature

```lua
GetCurrencyCostToUpgradeTamrielTome()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyCost | integer | The cost in currency tokens required to upgrade a Tamriel Tome. |

## Example

```lua
local currencyCost = GetCurrencyCostToUpgradeTamrielTome()
local currencyName = GetCurrencyName(CURT_TOME_TOKENS, IsCountSingularForm(currencyCost), false)
local tokenButtonString = zo_strformat(SI_TAMRIEL_TOMES_PREMIUM_PLUS_TOKEN_UPGRADE_LABEL, currencyCost, currencyName)
