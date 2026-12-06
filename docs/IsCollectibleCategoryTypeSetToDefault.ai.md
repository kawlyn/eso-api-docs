+++
title = "IsCollectibleCategoryTypeSetToDefault"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleCategoryTypeSetToDefault

Checks whether a specified collectible category type is set to the default value for a given actor category.

## Signature

```lua
IsCollectibleCategoryTypeSetToDefault([CollectibleCategoryType|#CollectibleCategoryType] collectibleCategoryType, [GameplayActorCategory|#GameplayActorCategory] actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | CollectibleCategoryType | The collectible category type to check. |
| actorCategory | GameplayActorCategory | The actor category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDefault | bool | True if the category type is set to default, false otherwise. |

## Example

```lua
return IsCollectibleCategoryTypeSetToDefault(self.categoryTypeToSetDefault, actorCategory)
