+++
title = "IsCollectibleAvailableToActorCategory"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleAvailableToActorCategory

Checks whether a collectible is available for a specific actor category.

## Signature

```lua
IsCollectibleAvailableToActorCategory(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of actor to check availability for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCollectibleAvailable | bool | True if the collectible is available for the specified actor category, false otherwise. |

## Example

```lua
local isAvailable = IsCollectibleAvailableToActorCategory(collectibleId, GAMEPLAY_ACTOR_CATEGORY_COMPANION)
