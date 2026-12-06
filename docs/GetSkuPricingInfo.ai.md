+++
title = "GetSkuPricingInfo"
api_version = "101051"
category = "General"
+++

# GetSkuPricingInfo

Retrieves the current price, base price, and currency type for a specific SKU definition ID.

## Signature

```lua
GetSkuPricingInfo(*integer* _skuDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The ID of the SKU definition to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentPrice | number | The current price of the SKU. |
| basePrice | number | The base price of the SKU. |
| currency | string | The currency type used for the price. |

## Example

```lua
local currentPrice, basePrice, currency = GetSkuPricingInfo(skuId)
