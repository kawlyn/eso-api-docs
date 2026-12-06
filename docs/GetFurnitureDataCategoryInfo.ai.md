+++
title = "GetFurnitureDataCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetFurnitureDataCategoryInfo

Retrieves the category and subcategory IDs for a furniture item based on its data ID.

## Signature

```lua
GetFurnitureDataCategoryInfo(integer furnitureDataId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The unique identifier for the furniture item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer:nilable | The category ID of the furniture item. |
| subcategoryId | integer:nilable | The subcategory ID of the furniture item. |

## Example

```lua
local categoryId = GetFurnitureDataCategoryInfo(furnitureDataId)
if categoryId then
    local categoryName = GetFurnitureCategoryInfo(categoryId)
    if categoryName ~= "" then
        return categoryName
    end
end
