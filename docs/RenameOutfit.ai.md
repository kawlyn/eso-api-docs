+++
title = "RenameOutfit"
api_version = "101051"
category = "General"
+++

# RenameOutfit

Renames an outfit for a specified actor category.

## Signature

```lua
RenameOutfit(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_, *luaindex* _outfitIndex_, *string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to rename the outfit for. |
| outfitIndex | luaindex | The index of the outfit to rename. |
| name | string | The new name for the outfit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RenameOutfit(actorCategory, outfitIndex, "New Outfit Name")
