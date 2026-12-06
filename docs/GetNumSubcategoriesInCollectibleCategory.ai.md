+++
title = "GetNumSubcategoriesInCollectibleCategory"
api_version = "101051"
category = "Collectibles"
+++

# GetNumSubcategoriesInCollectibleCategory

Returns the number of subcategories for a given top-level collectible category index.

## Signature

```lua
GetNumSubcategoriesInCollectibleCategory(*luaindex* _topLevelIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the top-level collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSubcategories | integer | The number of subcategories within the specified top-level category. |

## Example

```lua
local categoryIndex = 1
local numSubcategories = GetNumSubcategoriesInCollectibleCategory(categoryIndex)
for loopSubcategoryIndex = 1, numSubcategories do
    print("Subcategory index: " .. loopSubcategoryIndex)
end
