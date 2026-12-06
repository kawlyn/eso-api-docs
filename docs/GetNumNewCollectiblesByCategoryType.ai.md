+++
title = "GetNumNewCollectiblesByCategoryType"
api_version = "101051"
category = "Collectibles"
+++

# GetNumNewCollectiblesByCategoryType

Returns the number of new collectibles for a specific collectible category type.

## Signature

```lua
GetNumNewCollectiblesByCategoryType(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The type of collectible category to check for new items. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of new collectibles in the specified category type. |

## Example

```lua
local newPatronCollectibles = GetNumNewCollectiblesByCategoryType(COLLECTIBLE_CATEGORY_TYPE_TRIBUTE_PATRON)
