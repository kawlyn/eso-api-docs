+++
title = "GetLootCurrency"
api_version = "101051"
category = "General"
+++

# GetLootCurrency

Returns the amounts of a specific currency currently in the loot window.

## Signature

```lua
GetLootCurrency(type)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| type | CurrencyType|#CurrencyType | The specific currency type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unownedCurrency | integer | The amount of the specified currency currently in the loot window. |
| ownedCurrency | integer | The amount of the specified currency currently in the loot window. |

## Example

```lua
local unownedMoney, ownedMoney = GetLootCurrency(CURT_MONEY)
