+++
title = "IsCollectibleCategoryFavoritable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleCategoryFavoritable

Checks if a collectible category type allows items to be favorited.

## Signature

```lua
IsCollectibleCategoryFavoritable(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The collectible category type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeFavorited | bool | True if the category can be favorited, false otherwise. |

## Example

```lua
local categoryType = COLLECTIBLE_CATEGORY_TYPE_GENERAL
local canFavorite = IsCollectibleCategoryFavoritable(categoryType)
