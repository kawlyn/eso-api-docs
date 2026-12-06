+++
title = "IsCollectibleUsable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleUsable

Checks whether a collectible is usable for a specific actor category.

## Signature

```lua
IsCollectibleUsable(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUsable | bool | True if the collectible is usable, false otherwise. |

## Example

```lua
local usable = IsCollectibleUsable(12345, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
