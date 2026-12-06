+++
title = "GetPlayerMarketCurrency"
api_version = "101051"
category = "General"
+++

# GetPlayerMarketCurrency

Retrieves the current amount of a specified market currency type for the player.

## Signature

```lua
GetPlayerMarketCurrency(*[MarketCurrencyType|#MarketCurrencyType]* _type_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| type | [MarketCurrencyType|#MarketCurrencyType] | The market currency type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyAmount | integer | The current amount of the specified market currency. |

## Example

```lua
local marketCurrencyType = MARKET_CURRENCY_TYPE_GOLD
local currencyAmount = GetPlayerMarketCurrency(marketCurrencyType)
print("Current amount: " .. currencyAmount)
