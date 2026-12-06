+++
title = "SetCurrency"
api_version = "101051"
category = "General"
+++

# SetCurrency

Sets the currency type and amount on a tooltip.

## Signature

```lua
SetCurrency(*[CurrencyType|#CurrencyType]* _currencyType_, *integer* _quantity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to display. |
| quantity | integer | The amount of the currency to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetCurrency(entry.currencyType, entry.currencyAmount)
