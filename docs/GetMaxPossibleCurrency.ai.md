+++
title = "GetMaxPossibleCurrency"
api_version = "101051"
category = "General"
+++

# GetMaxPossibleCurrency

Returns the maximum possible amount of a specific currency type at a specified location.

## Signature

```lua
GetMaxPossibleCurrency(*[CurrencyType|#CurrencyType]* _currencyType_, *[CurrencyLocation|#CurrencyLocation]* _currencyLocation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency to check. |
| currencyLocation | CurrencyLocation | The location of the currency to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| max | integer | The maximum possible amount of the currency. |

## Example

```lua
local maxCarried = GetMaxPossibleCurrency(CURT_GOLD, CURRENCY_LOCATION_CHARACTER)
