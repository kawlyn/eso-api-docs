+++
title = "SetCollectibleCategoryTypeToDefault"
api_version = "101051"
category = "Collectibles"
+++

# SetCollectibleCategoryTypeToDefault

Sets a collectible category type to its default value based on the provided actor category.

## Signature

```lua
SetCollectibleCategoryTypeToDefault(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | CollectibleCategoryType | The collectible category type to set to default. |
| actorCategory | GameplayActorCategory | The actor category used to determine the default. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCollectibleCategoryTypeToDefault(self.categoryTypeToSetDefault, actorCategory)
