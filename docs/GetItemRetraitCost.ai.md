+++
title = "GetItemRetraitCost"
api_version = "101051"
category = "General"
+++

# GetItemRetraitCost

Returns the cost, currency type, and currency location required to retrait an item.

## Signature

```lua
GetItemRetraitCost()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| retraitCost | integer | The cost required to retrait the item. |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency required. |
| currencyLocation | [CurrencyLocation|#CurrencyLocation] | The location of the currency required. |

## Example

```lua
local retraitCost, retraitCurrency, retraitCurrencyLocation = GetItemRetraitCost()
