+++
title = "GetAchievementCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetAchievementCategoryInfo

Retrieves information about an achievement category at the specified index.

## Signature

```lua
GetAchievementCategoryInfo(*luaindex* _topLevelIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the achievement category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the achievement category. |
| numSubCatgories | integer | The number of sub-categories. |
| numAchievements | integer | The number of achievements in the category. |
| earnedPoints | integer | The number of points earned for the category. |
| totalPoints | integer | The total number of points available for the category. |
| hidesPoints | bool | Whether the points are hidden. |

## Example

```lua
local numCategories = GetNumAchievementCategories()
for i = 1, numCategories do
    local categoryName, numSubCategories, numAchievements, earnedPoints, totalPoints, hidesPoints = GetAchievementCategoryInfo(i)
end
