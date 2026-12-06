+++
title = "PreviewTradingHouseSearchResultItemAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PreviewTradingHouseSearchResultItemAction

Triggers an item preview action for a trading house search result item.

## Signature

```lua
PreviewTradingHouseSearchResultItemAction(luaindex index, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result item. |
| variation | luaindex | The index of the item variation. |
| action | luaindex | The index of the action to preview. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewTradingHouseSearchResultItemAction(1, 0, 0)
