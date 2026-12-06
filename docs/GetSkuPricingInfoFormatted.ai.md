+++
title = "GetSkuPricingInfoFormatted"
api_version = "101051"
category = "General"
+++

# GetSkuPricingInfoFormatted

Returns formatted strings for the current and base prices of a specified SKU definition.

## Signature

```lua
GetSkuPricingInfoFormatted(integer skuDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The ID of the SKU definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentPrice | string | The formatted current price string. |
| basePrice | string | The formatted base price string. |

## Example

```lua
local currentPriceString, basePriceString = GetSkuPricingInfoFormatted(skuId)
