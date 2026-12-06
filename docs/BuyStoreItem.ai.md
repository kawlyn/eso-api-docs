+++
title = "BuyStoreItem"
api_version = "101051"
category = "General"
+++

# BuyStoreItem

Purchases a specified quantity of an item from the store.

## Signature

```lua
BuyStoreItem(*luaindex* _entryIndex_, *integer* _quantity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the item entry in the store. |
| quantity | integer | The number of items to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
BuyStoreItem(storeIndex, 1)
