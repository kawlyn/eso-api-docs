+++
title = "DoesCollectibleCategoryContainAnyCollectiblesWithUserFlags"
api_version = "101051"
category = "Collectibles"
+++

# DoesCollectibleCategoryContainAnyCollectiblesWithUserFlags

Checks if a collectible category contains any collectibles with the specified user flags.

## Signature

```lua
DoesCollectibleCategoryContainAnyCollectiblesWithUserFlags(*[CollectibleCategoryType|#CollectibleCategoryType]* _categoryType_, *[CollectibleUserFlags|#CollectibleUserFlags]* _userFlags_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryType | [CollectibleCategoryType|#CollectibleCategoryType] | Collectible category type to check. |
| userFlags | [CollectibleUserFlags|#CollectibleUserFlags] | User flags to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| containsCollectible | bool | True if the category contains collectibles with the flags, otherwise false. |

## Example

```lua
local hasFavoriteMounts = DoesCollectibleCategoryContainAnyCollectiblesWithUserFlags(COLLECTIBLE_CATEGORY_TYPE_MOUNT, COLLECTIBLE_USER_FLAG_FAVORITE)
