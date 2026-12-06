+++
title = "SetPreviewingUnequippedOutfitInPreviewCollection"
api_version = "101051"
category = "General"
+++

# SetPreviewingUnequippedOutfitInPreviewCollection

Sets the preview collection to show an unequipped outfit for a specific actor category.

## Signature

```lua
SetPreviewingUnequippedOutfitInPreviewCollection(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to preview the unequipped outfit for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetPreviewingUnequippedOutfitInPreviewCollection(actorCategory)
