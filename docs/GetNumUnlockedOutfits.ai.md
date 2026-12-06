+++
title = "GetNumUnlockedOutfits"
api_version = "101051"
category = "General"
+++

# GetNumUnlockedOutfits

Returns the number of unlocked outfits for a specified actor category.

## Signature

```lua
GetNumUnlockedOutfits([GameplayActorCategory|#GameplayActorCategory] actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check for unlocked outfits. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numOutfits | integer | The number of unlocked outfits for the specified actor category. |

## Example

```lua
local numOutfits = GetNumUnlockedOutfits(GAMEPLAY_ACTOR_CATEGORY_PLAYER)
for i = 1, numOutfits do
    -- Process outfit i
end
