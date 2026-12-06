+++
title = "GetMarketCurrencyTypeFromCurrencyType"
api_version = "101051"
category = "General"
+++

# GetMarketCurrencyTypeFromCurrencyType

Returns the market currency type associated with the specified currency type.

## Signature

```lua
GetMarketCurrencyTypeFromCurrencyType(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The currency type to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketCurrencyType | MarketCurrencyType | The market currency type corresponding to the input. |

## Example

```lua
local marketCurrencyType = GetMarketCurrencyTypeFromCurrencyType(currencyType)
