+++
title = "IsCollectibleActive"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleActive

Checks whether a collectible is active for a specified actor category.

## Signature

```lua
IsCollectibleActive(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The actor category to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | True if the collectible is active, false otherwise. |

## Example

```lua
local isActive = IsCollectibleActive(collectibleId, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
if isActive then
    print("Collectible is active")
end
