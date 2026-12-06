+++
title = "GetOutfitName"
api_version = "101051"
category = "General"
+++

# GetOutfitName

Returns the name of the outfit at the specified index for the given actor category.

## Signature

```lua
GetOutfitName(*[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_, *luaindex* _outfitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | GameplayActorCategory | The category of the actor. |
| outfitIndex | luaindex | The index of the outfit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the outfit. |

## Example

```lua
local outfitName = GetOutfitName(GAMEPLAY_ACTOR_CATEGORY_COMPANION, 1)
print(outfitName)
