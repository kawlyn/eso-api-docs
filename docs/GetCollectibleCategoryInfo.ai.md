+++
title = "GetCollectibleCategoryInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryInfo

Returns information about a collectible category, including its name, the number of subcategories and collectibles, and unlock status.

## Signature

```lua
GetCollectibleCategoryInfo(luaindex topLevelIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the collectible category. |
| numSubCatgories | integer | The number of subcategories in the category. |
| numCollectibles | integer | The total number of collectibles in the category. |
| unlockedCollectibles | integer | The number of unlocked collectibles in the category. |
| totalCollectibles | integer | The total number of collectibles in the category. |
| hidesLocked | bool | Whether locked collectibles are hidden in the category. |

## Example

No examples found in call sites.
