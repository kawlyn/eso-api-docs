+++
title = "HasAnyUnlockedCollectiblesByCategoryType"
api_version = "101051"
category = "Collectibles"
+++

# HasAnyUnlockedCollectiblesByCategoryType

Checks whether any collectibles are unlocked within the specified category type.

## Signature

```lua
HasAnyUnlockedCollectiblesByCategoryType(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The type of collectible category to check for unlocked items. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAnyUnlocked | bool | True if at least one collectible in the specified category is unlocked; otherwise, false. |

## Example

```lua
local hasMounts = HasAnyUnlockedCollectiblesByCategoryType(COLLECTIBLE_CATEGORY_TYPE_MOUNT)
