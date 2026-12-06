+++
title = "GetItemReconstructionCurrencyOptionCost"
api_version = "101051"
category = "General"
+++

# GetItemReconstructionCurrencyOptionCost

Returns the cost required to reconstruct an item set using a specific currency type.

## Signature

```lua
GetItemReconstructionCurrencyOptionCost(*integer* _itemSetId_, *[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency used for reconstruction. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer:nilable | The cost required for reconstruction, or nil if the option is not available. |

## Example

```lua
local cost = GetItemReconstructionCurrencyOptionCost(itemSetId, CURRENCY_TYPE_GOLD)
