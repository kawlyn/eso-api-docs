+++
title = "DoesMarketProductCategoryContainFilteredProducts"
api_version = "101051"
category = "General"
+++

# DoesMarketProductCategoryContainFilteredProducts

Checks if a specific market product category contains products that match the provided filter types.

## Signature

```lua
DoesMarketProductCategoryContainFilteredProducts(displayGroup, topLevelIndex, categoryIndex, filterTypes)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayGroup | [MarketDisplayGroup|#MarketDisplayGroup] | The market display group to check. |
| topLevelIndex | luaindex | The top-level index of the category. |
| categoryIndex | luaindex:nilable | The index of the category to check. |
| filterTypes | integer | The filter types to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| containsProducts | bool | True if the category contains filtered products, false otherwise. |

## Example

```lua
if DoesMarketProductCategoryContainFilteredProducts(displayGroup, topLevelIndex, categoryIndex, filterType) then
    return true
end
