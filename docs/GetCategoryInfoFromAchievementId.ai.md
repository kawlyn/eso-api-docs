+++
title = "GetCategoryInfoFromAchievementId"
api_version = "101051"
category = "General"
+++

# GetCategoryInfoFromAchievementId

Retrieves the category information for a specific achievement ID.

## Signature

```lua
GetCategoryInfoFromAchievementId(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex:nilable | The index of the top-level category. |
| categoryIndex | luaindex:nilable | The index of the sub-category. |
| achievementIndex | luaindex:nilable | The index of the achievement within its category. |

## Example

```lua
local categoryIndex, subCategoryIndex, achievementIndex = GetCategoryInfoFromAchievementId(achievementId)
