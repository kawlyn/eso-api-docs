+++
title = "IsCollectibleCategoryActiveCompanionUsable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleCategoryActiveCompanionUsable

Checks whether a collectible category is usable by the active companion.

## Signature

```lua
IsCollectibleCategoryActiveCompanionUsable(collectibleCategoryType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The type of collectible category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUsable | bool | True if the category is usable by the active companion, false otherwise. |

## Example

```lua
local categoryType = GAMEPLAY_ACTOR_CATEGORY_COMPANION
local isUsable = IsCollectibleCategoryActiveCompanionUsable(categoryType)
