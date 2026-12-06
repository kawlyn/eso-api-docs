+++
title = "CancelTradingHouseListing"
api_version = "101051"
category = "General"
+++

# CancelTradingHouseListing

Cancels a trading house listing specified by the provided index.

## Signature

```lua
CancelTradingHouseListing(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house listing to cancel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CancelTradingHouseListing(dialog.listingIndex)
