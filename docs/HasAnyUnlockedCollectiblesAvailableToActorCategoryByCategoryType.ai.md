+++
title = "HasAnyUnlockedCollectiblesAvailableToActorCategoryByCategoryType"
api_version = "101051"
category = "Collectibles"
+++

# HasAnyUnlockedCollectiblesAvailableToActorCategoryByCategoryType

Checks whether there are any unlocked collectibles of a specific category type available to a specific actor category.

## Signature

```lua
HasAnyUnlockedCollectiblesAvailableToActorCategoryByCategoryType(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | CollectibleCategoryType | The type of collectible category to check. |
| actorCategory | GameplayActorCategory | The actor category to check availability against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAnyUnlocked | bool | Returns true if there are unlocked collectibles available, otherwise false. |

## Example

```lua
local hasAny = HasAnyUnlockedCollectiblesAvailableToActorCategoryByCategoryType(COLLECTIBLE_CATEGORY_TYPE_MOUNT, ACTOR_CATEGORY_PLAYER)
