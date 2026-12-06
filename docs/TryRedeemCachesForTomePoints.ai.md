+++
title = "TryRedeemCachesForTomePoints"
api_version = "101051"
category = "General"
+++

# TryRedeemCachesForTomePoints

Attempts to redeem a specified number of currency caches for tome points.

## Signature

```lua
TryRedeemCachesForTomePoints(numToRedeem)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numToRedeem | integer | The number of caches to redeem. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local quantity = tonumber(dialog.data.quantity)
if quantity and quantity > 0 then
    local maxQuantity = GetPlayerStoredCurrencyAmount(CURT_TOME_POINT_CACHES)
    if quantity <= maxQuantity then
        TryRedeemCachesForTomePoints(quantity)
    end
end
