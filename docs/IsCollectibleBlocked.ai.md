+++
title = "IsCollectibleBlocked"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleBlocked

Checks whether a collectible is blocked for a specific actor category.

## Signature

```lua
IsCollectibleBlocked(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | None |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBlocked | bool | None |

## Example

```lua
return IsCollectibleBlocked(self.collectibleId, actorCategory)
```
