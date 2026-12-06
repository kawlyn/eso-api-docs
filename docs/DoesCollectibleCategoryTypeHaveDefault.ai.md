+++
title = "DoesCollectibleCategoryTypeHaveDefault"
api_version = "101051"
category = "Collectibles"
+++

# DoesCollectibleCategoryTypeHaveDefault

Checks whether a collectible category type has a default collectible defined for a specific actor category.

## Signature

```lua
DoesCollectibleCategoryTypeHaveDefault(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | CollectibleCategoryType | The type of collectible category to check. |
| actorCategory | GameplayActorCategory | The actor category to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasDefault | bool | True if a default collectible exists for the category and actor; otherwise, false. |

## Example

```lua
local categoryType = COLLECTIBLE_CATEGORY_TYPE_MOUNTS
local actorCategory = ACTOR_CATEGORY_PLAYER
if DoesCollectibleCategoryTypeHaveDefault(categoryType, actorCategory) then
    print("Category has a default collectible.")
end
