+++
title = "TradeRemoveItem"
api_version = "101051"
category = "General"
+++

# TradeRemoveItem

Removes an item from the trade window at the specified index.

## Signature

```lua
TradeRemoveItem(*luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeIndex | luaindex | The index of the item slot in the trade window to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tradeIndex = 1
TradeRemoveItem(tradeIndex)
