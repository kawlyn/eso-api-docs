+++
title = "GetCollectibleSubCategoryInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleSubCategoryInfo

Returns information about a collectible sub-category, including its name and the count of collectibles within it.

## Signature

```lua
GetCollectibleSubCategoryInfo(luaindex topLevelIndex, luaindex subCategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible top-level category. |
| subCategoryIndex | luaindex | The index of the collectible sub-category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the sub-category. |
| numCollectibles | integer | The total number of collectibles in the sub-category. |
| unlockedCollectibles | integer | The number of unlocked collectibles in the sub-category. |
| totalCollectibles | integer | The total number of collectibles in the sub-category. |

## Example

No examples found in call sites.
