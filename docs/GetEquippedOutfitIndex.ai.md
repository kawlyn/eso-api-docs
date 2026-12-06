+++
title = "GetEquippedOutfitIndex"
api_version = "101051"
category = "General"
+++

# GetEquippedOutfitIndex

Returns the index of the currently equipped outfit for a specific actor category.

## Signature

```lua
GetEquippedOutfitIndex(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitIndex | luaindex:nilable | The index of the currently equipped outfit. |

## Example

```lua
local currentlyEquippedOutfitIndex = ZO_OUTFIT_MANAGER:GetEquippedOutfitIndex(GAMEPLAY_ACTOR_CATEGORY_COMPANION)
