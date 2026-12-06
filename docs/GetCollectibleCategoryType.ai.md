+++
title = "GetCollectibleCategoryType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryType

Returns the category type for a specified collectible ID.

## Signature

```lua
GetCollectibleCategoryType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The category type of the collectible. |

## Example

```lua
local collectibleCategory = GetCollectibleCategoryType(relevantCollectible)
if collectibleCategory == COLLECTIBLE_CATEGORY_TYPE_CHAPTER then
    formatterStringId = SI_COLLECTIBLE_REQUIRED_TO_USE_ITEM_UPGRADE
end
