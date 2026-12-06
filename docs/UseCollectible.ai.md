+++
title = "UseCollectible"
api_version = "101051"
category = "Collectibles"
+++

# UseCollectible

Attempts to use a collectible by its ID, optionally specifying the actor category.

## Signature

```lua
UseCollectible(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to use. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor to use the collectible on. This parameter is optional. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local collectibleId = 12345
local actorCategory = GAMEPLAYACTORCATEGORY_PLAYER
UseCollectible(collectibleId, actorCategory)
