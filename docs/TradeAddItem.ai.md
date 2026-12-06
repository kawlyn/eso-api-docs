+++
title = "TradeAddItem"
api_version = "101051"
category = "General"
+++

# TradeAddItem

Adds an item from a specific bag and slot to the trade window.

## Signature

```lua
TradeAddItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex:nilable* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag containing the item. |
| slotIndex | integer | The slot index within the bag. |
| tradeIndex | luaindex:nilable | The specific trade slot index to add the item to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TradeAddItem(bagId, slotIndex, tradeIndex)
