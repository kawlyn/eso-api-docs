+++
title = "LootCurrency"
api_version = "101051"
category = "General"
+++

# LootCurrency

Triggers the loot process for a specific currency type.

## Signature

```lua
LootCurrency(*[CurrencyType|#CurrencyType]* _type_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| type | [CurrencyType|#CurrencyType] | The specific currency type to loot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
LootCurrency(currencyType)
