+++
title = "ClearPendingItemPurchase"
api_version = "101051"
category = "General"
+++

# ClearPendingItemPurchase

Clears the pending item purchase state when a user cancels a trading house purchase dialog.

## Signature

```lua
ClearPendingItemPurchase()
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
local function OnCancel(dialog)
    ClearPendingItemPurchase()
end
