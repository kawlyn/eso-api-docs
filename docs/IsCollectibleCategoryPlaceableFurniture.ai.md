+++
title = "IsCollectibleCategoryPlaceableFurniture"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleCategoryPlaceableFurniture

Checks if a collectible category is placeable furniture.

## Signature

```lua
IsCollectibleCategoryPlaceableFurniture(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | CollectibleCategoryType | The type of collectible category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaceable | bool | True if the category is placeable furniture, otherwise false. |

## Example

```lua
if IsCollectibleCategoryPlaceableFurniture(categoryType) then
    -- Handle placeable furniture logic
end
