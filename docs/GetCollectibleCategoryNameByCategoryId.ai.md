+++
title = "GetCollectibleCategoryNameByCategoryId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryNameByCategoryId

Returns the localized name of a collectible category given its category ID.

## Signature

```lua
GetCollectibleCategoryNameByCategoryId(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | The localized name of the collectible category. |

## Example

```lua
local categoryName = GetCollectibleCategoryNameByCategoryId(categoryId)
