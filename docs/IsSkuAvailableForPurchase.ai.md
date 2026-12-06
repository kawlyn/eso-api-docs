+++
title = "IsSkuAvailableForPurchase"
api_version = "101051"
category = "General"
+++

# IsSkuAvailableForPurchase

Checks if a specific SKU definition ID is available for purchase.

## Signature

```lua
IsSkuAvailableForPurchase(*integer* _skuDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The SKU definition ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSkuAvailableForPurchase | bool | True if the SKU is available for purchase, false otherwise. |

## Example

```lua
local skuId = 12345
if IsSkuAvailableForPurchase(skuId) then
    print("Sku is available")
end
