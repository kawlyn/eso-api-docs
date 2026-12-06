+++
title = "GetItemSetCollectionCategoryParentId"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryParentId

Returns the ID of the parent category for a given item set collection category.

## Signature

```lua
GetItemSetCollectionCategoryParentId(integer categoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the item set collection category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| parentCategoryId | integer | The ID of the parent category, or 0 if the category has no parent. |

## Example

```lua
local parentCategoryId = GetItemSetCollectionCategoryParentId(categoryId)
if parentCategoryId ~= 0 then
    self.parentCategoryData = ITEM_SET_COLLECTIONS_DATA_MANAGER:GetOrCreateItemSetCollectionCategoryData(parentCategoryId)
    self.parentCategoryData:AddSubcategoryData(self)
end
