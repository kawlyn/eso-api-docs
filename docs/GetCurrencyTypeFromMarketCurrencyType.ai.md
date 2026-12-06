+++
title = "GetCurrencyTypeFromMarketCurrencyType"
api_version = "101051"
category = "General"
+++

# GetCurrencyTypeFromMarketCurrencyType

Converts a market currency type identifier to its corresponding standard currency type identifier.

## Signature

```lua
GetCurrencyTypeFromMarketCurrencyType(*[MarketCurrencyType|#MarketCurrencyType]* _marketCurrencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketCurrencyType | MarketCurrencyType | The market currency type to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The standard currency type corresponding to the input market currency type. |

## Example

```lua
local currencyType = GetCurrencyTypeFromMarketCurrencyType(MKCT_CROWN_GEMS)
