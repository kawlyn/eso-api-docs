+++
title = "DoesAnyMarketProductPresentationMatchFilter"
api_version = "101051"
category = "General"
+++

# DoesAnyMarketProductPresentationMatchFilter

Checks if a market product matches specific filter types and returns pricing details if a match is found.

## Signature

```lua
DoesAnyMarketProductPresentationMatchFilter(*integer* _marketProductId_, *integer* _filterTypes_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |
| filterTypes | integer | The filter types to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [MarketCurrencyType|#MarketCurrencyType] | The currency type of the product. |
| cost | integer:nilable | The cost of the product. |
| costAfterDiscount | integer:nilable | The cost of the product after discount. |
| discountPercent | integer | The discount percentage applied. |
| esoPlusCost | integer:nilable | The cost of the product for ESO Plus members. |

## Example

```lua
local isCrownStore = DoesAnyMarketProductPresentationMatchFilter(marketProductId, MARKET_PRODUCT_FILTER_TYPE_COST_CROWNS) or
                      DoesAnyMarketProductPresentationMatchFilter(marketProductId, MARKET_PRODUCT_FILTER_TYPE_COST_CROWN_GEMS)
