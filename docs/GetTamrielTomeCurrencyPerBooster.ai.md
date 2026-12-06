+++
title = "GetTamrielTomeCurrencyPerBooster"
api_version = "101051"
category = "General"
+++

# GetTamrielTomeCurrencyPerBooster

Returns the amount of Tome Points awarded per item booster.

## Signature

```lua
GetTamrielTomeCurrencyPerBooster()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyAmount | integer | The amount of Tome Points awarded per item booster. |

## Example

```lua
local currencyPerBooster = GetTamrielTomeCurrencyPerBooster()
local postCurrencyAmount = currencyAmount + (data.quantity * currencyPerBooster)
