+++
title = "GetHotbarForCollectibleCategoryId"
api_version = "101051"
category = "Collectibles"
+++

# GetHotbarForCollectibleCategoryId

Returns the hotbar category associated with the given collectible category ID.

## Signature

```lua
GetHotbarForCollectibleCategoryId(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The hotbar category associated with the collectible category ID, or nil if none exists. |

## Example

```lua
local categoryData = collectibleData:GetCategoryData()
local hotbarCategory = GetHotbarForCollectibleCategoryId(categoryData.categoryId)
if hotbarCategory then
    local hotbarCategories = {hotbarCategory, HOTBAR_CATEGORY_QUICKSLOT_WHEEL}
end
