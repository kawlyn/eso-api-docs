+++
title = "ConfirmPendingItemPurchase"
api_version = "101051"
category = "General"
+++

# ConfirmPendingItemPurchase

Confirms a pending item purchase in the Trading House.

## Signature

```lua
ConfirmPendingItemPurchase()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local dialog = ZO_Dialogs:ShowDialog("TradingHousePurchase", ...)
-- Inside the callback
ConfirmPendingItemPurchase()
