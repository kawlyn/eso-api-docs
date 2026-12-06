+++
title = "GetTotalUnlockedCollectiblesByCategoryType"
api_version = "101051"
category = "Collectibles"
+++

# GetTotalUnlockedCollectiblesByCategoryType

Returns the total number of unlocked collectibles for a specific category type.

## Signature

```lua
GetTotalUnlockedCollectiblesByCategoryType(*[CollectibleCategoryType|#CollectibleCategoryType]* _collectibleCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleCategoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The type of collectible category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The total number of unlocked collectibles for the specified category type. |

## Example

```lua
local numHousesUnlocked = GetTotalUnlockedCollectiblesByCategoryType(COLLECTIBLE_CATEGORY_TYPE_HOUSE)
