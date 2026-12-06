+++
title = "DoesBankHoldCurrency"
api_version = "101051"
category = "General"
+++

# DoesBankHoldCurrency

Checks whether the specified bank bag contains currency items.

## Signature

```lua
DoesBankHoldCurrency(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bank bag ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesBankHoldCurrency | bool | True if the bank bag holds currency items, false otherwise. |

## Example

```lua
local shouldHaveCurrencyEntry = DoesBankHoldCurrency(GetBankingBag())
