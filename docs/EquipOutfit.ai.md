+++
title = "EquipOutfit"
api_version = "101051"
category = "General"
+++

# EquipOutfit

Equips the specified outfit for the given actor category.

## Signature

```lua
EquipOutfit(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_, *luaindex* _outfitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor to equip the outfit for. |
| outfitIndex | luaindex | The index of the outfit to equip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_OUTFIT_MANAGER:EquipOutfit(GAMEPLAY_ACTOR_CATEGORY_COMPANION, 1)
