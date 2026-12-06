+++
title = "DoesMarketProductCategoryOrSubcategoriesContainFilteredProducts"
api_version = "101051"
category = "General"
+++

# DoesMarketProductCategoryOrSubcategoriesContainFilteredProducts

Checks if a specific market product category or its subcategories contain products that match the specified filter types.

## Signature

```lua
DoesMarketProductCategoryOrSubcategoriesContainFilteredProducts(displayGroup, topLevelIndex, categoryIndex, filterTypes)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayGroup | [MarketDisplayGroup|#MarketDisplayGroup] | The market display group to check. |
| topLevelIndex | luaindex | The index of the top-level category. |
| categoryIndex | luaindex:nilable | The index of the specific category, or nil for the top level. |
| filterTypes | integer | The types of filters to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| containsProducts | bool | True if the category or subcategories contain filtered products, false otherwise. |

## Example

```lua
if DoesMarketProductCategoryOrSubcategoriesContainFilteredProducts(MARKET_DISPLAY_GROUP, 1, 0, FILTER_TYPE_ALL) then
    -- Logic to handle category containing filtered products
end
