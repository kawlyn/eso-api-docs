+++
title = "GetAchievementSubCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetAchievementSubCategoryInfo

Returns information about a specific achievement sub-category, including its name, achievement count, and point totals.

## Signature

```lua
GetAchievementSubCategoryInfo(*luaindex* _topLevelIndex_, *luaindex* _subCategoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the top-level category. |
| subCategoryIndex | luaindex | The index of the sub-category within the top-level category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the sub-category. |
| numAchievements | integer | The number of achievements in the sub-category. |
| earnedPoints | integer | The number of points earned for the sub-category. |
| totalPoints | integer | The total number of points available for the sub-category. |
| hidesPoints | bool | Whether the sub-category hides points. |

## Example

```lua
local subCategoryName, subNumAchievements = GetAchievementSubCategoryInfo(categoryIndex, subCategoryIndex)
