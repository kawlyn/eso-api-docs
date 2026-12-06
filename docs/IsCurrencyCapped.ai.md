+++
title = "IsCurrencyCapped"
api_version = "101051"
category = "General"
+++

# IsCurrencyCapped

Checks if a specific currency amount has reached its maximum limit.

## Signature

```lua
IsCurrencyCapped(currencyType, currencyLocation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency to check. |
| currencyLocation | CurrencyLocation | The location of the currency to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCapped | bool | True if the currency amount is at its cap, false otherwise. |

## Example

```lua
local isCapped = IsCurrencyCapped(CURRENCY_TYPE_GOLD, CURRENCY_LOCATION_BANK)
