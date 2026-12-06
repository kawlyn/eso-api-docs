+++
title = "GetGuildSpecificItemInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildSpecificItemInfo

Retrieves detailed information about a specific item in the guild store.

## Signature

```lua
GetGuildSpecificItemInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the item in the guild store. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture of the item. |
| itemName | string | The name of the item. |
| quality | integer | The quality level of the item. |
| stackCount | integer | The number of items in the stack. |
| requiredLevel | integer | The minimum level required to use the item. |
| requiredChampionRank | integer | The minimum champion rank required to use the item. |
| purchasePrice | integer | The price of the item. |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency used to purchase the item. |

## Example

No examples found in call sites.
