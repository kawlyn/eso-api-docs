+++
title = "IsCollectiblePresentInEffectivelyEquippedOutfit"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectiblePresentInEffectivelyEquippedOutfit

Checks if a collectible is present in the effectively equipped outfit for a specified actor category.

## Signature

```lua
IsCollectiblePresentInEffectivelyEquippedOutfit([GameplayActorCategory|#GameplayActorCategory] actorCategory, integer collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check. |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPresent | bool | True if the collectible is present in the effectively equipped outfit, false otherwise. |

## Example

```lua
local isPresent = IsCollectiblePresentInEffectivelyEquippedOutfit(GAMEPLAY_ACTOR_CATEGORY_PLAYER, collectibleId)
