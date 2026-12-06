+++
title = "GetAchievementsSearchResult"
api_version = "101051"
category = "General"
+++

# GetAchievementsSearchResult

Retrieves the category, subcategory, and achievement indices for a specific achievement search result.

## Signature

```lua
GetAchievementsSearchResult(*luaindex* _searchResultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchResultIndex | luaindex | The index of the achievement search result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the achievement category. |
| subcategoryIndex | luaindex:nilable | The index of the achievement subcategory, or nil if the achievement has no subcategory. |
| achievementIndex | luaindex | The index of the achievement. |

## Example

```lua
local categoryIndex, subcategoryIndex, achievementIndex = GetAchievementsSearchResult(i)
