+++
title = "GetFurnitureCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetFurnitureCategoryInfo

Retrieves information about a furniture category, including its display name, parent category, trading house availability, and sort order.

## Signature

```lua
GetFurnitureCategoryInfo(*integer* _furnitureCategoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCategoryId | integer | The ID of the furniture category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The localized display name of the category. |
| parentCategoryId | integer:nilable | The ID of the parent category, or nil if the category has no parent. |
| availableInTradingHouse | bool | Whether the category is available in the trading house. |
| categoryOrder | integer | The sort order of the category. |

## Example

```lua
local categoryName, _, _, categoryOrder = GetFurnitureCategoryInfo(categoryId)
if categoryName then
    print(categoryName)
end
