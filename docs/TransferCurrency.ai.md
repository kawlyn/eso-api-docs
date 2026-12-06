+++
title = "TransferCurrency"
api_version = "101051"
category = "General"
+++

# TransferCurrency

Moves a specified amount of a specific currency type from one location to another.

## Signature

```lua
TransferCurrency(*[CurrencyType|#CurrencyType]* _currencyType_, *integer* _amount_, *[CurrencyLocation|#CurrencyLocation]* _fromLocation_, *[CurrencyLocation|#CurrencyLocation]* _toLocation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to transfer. |
| amount | integer | The amount of currency to transfer. |
| fromLocation | [CurrencyLocation|#CurrencyLocation] | The source location of the currency. |
| toLocation | [CurrencyLocation|#CurrencyLocation] | The destination location for the currency. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TransferCurrency(CURT_MONEY, 100, CURRENCY_LOCATION_CHARACTER, CURRENCY_LOCATION_GUILD_BANK)
