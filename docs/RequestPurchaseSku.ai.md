+++
title = "RequestPurchaseSku"
api_version = "101051"
category = "General"
+++

# RequestPurchaseSku

Initiates a purchase request for a specific SKU definition and returns the unique request ID.

## Signature

```lua
RequestPurchaseSku(*integer* _skuDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The ID of the SKU definition to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requestId | integer | The unique ID of the purchase request. |

## Example

```lua
local purchaseRequestId = RequestPurchaseSku(skuId)
