+++
title = "GetCurrencyAmount"
api_version = "101051"
category = "General"
+++

# GetCurrencyAmount

Returns the current amount of a specific currency at a specified location.

## Signature

```lua
GetCurrencyAmount(*[CurrencyType|#CurrencyType]* _currencyType_, *[CurrencyLocation|#CurrencyLocation]* _currencyLocation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency to query. |
| currencyLocation | CurrencyLocation | The location of the currency to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The current amount of the specified currency. |

## Example

```lua
local amount = GetCurrencyAmount(CURT_GOLD, CURRENCY_LOCATION_CHARACTER)
