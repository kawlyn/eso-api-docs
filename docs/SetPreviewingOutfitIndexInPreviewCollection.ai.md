+++
title = "SetPreviewingOutfitIndexInPreviewCollection"
api_version = "101051"
category = "General"
+++

# SetPreviewingOutfitIndexInPreviewCollection

Sets the outfit index for a specific actor category in the preview collection.

## Signature

```lua
SetPreviewingOutfitIndexInPreviewCollection(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_, *luaindex* _outfitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to set the outfit index for. |
| outfitIndex | luaindex | The index of the outfit to preview. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetPreviewingOutfitIndexInPreviewCollection(GameplayActorCategory.Player, 0)
