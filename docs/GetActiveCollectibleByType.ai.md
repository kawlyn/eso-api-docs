+++
title = "GetActiveCollectibleByType"
api_version = "101051"
category = "Collectibles"
+++

# GetActiveCollectibleByType

Returns the collectible ID of the currently active collectible for the specified category type and actor category.

## Signature

```lua
GetActiveCollectibleByType(*[CollectibleCategoryType|#CollectibleCategoryType]* _categoryType_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryType | CollectibleCategoryType | The type of collectible category to search. |
| actorCategory | GameplayActorCategory | The actor category to filter by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID of the active collectible, or 0 if none are active. |

## Example

```lua
local activeMountId = GetActiveCollectibleByType(COLLECTIBLE_CATEGORY_TYPE_MOUNT, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
if activeMountId ~= 0 then
    local collectibleData = ZO_COLLECTIBLE_DATA_MANAGER:GetCollectibleDataById(activeMountId)
    print(collectibleData:GetName())
end
