+++
title = "GetRecallCurrency"
api_version = "101051"
category = "General"
+++

# GetRecallCurrency

Returns the currency type required for a recall travel node.

## Signature

```lua
GetRecallCurrency(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the recall travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currency | [CurrencyType|#CurrencyType] | The currency type required for the recall travel node. |

## Example

```lua
local cost = GetRecallCost(destination)
local currency = GetRecallCurrency(destination)
local canAffordRecall = cost <= GetCurrencyAmount(currency, CURRENCY_LOCATION_CHARACTER)
