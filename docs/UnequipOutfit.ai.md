+++
title = "UnequipOutfit"
api_version = "101051"
category = "General"
+++

# UnequipOutfit

Removes the currently equipped outfit for the specified actor category.

## Signature

```lua
UnequipOutfit(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | GameplayActorCategory | The category of the actor to unequip the outfit for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_OUTFIT_MANAGER:UnequipOutfit(GAMEPLAY_ACTOR_CATEGORY_COMPANION)
