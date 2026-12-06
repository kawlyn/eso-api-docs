+++
title = "GetAchievementId"
api_version = "101051"
category = "General"
+++

# GetAchievementId

Retrieves the achievement ID for a specific achievement based on its indices.

## Signature

```lua
GetAchievementId(luaindex topLevelIndex, luaindex:nilable categoryIndex, luaindex achievementIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The top-level index of the achievement category. |
| categoryIndex | luaindex:nilable | The category index of the achievement. |
| achievementIndex | luaindex | The index of the specific achievement within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID. |

## Example

```lua
local achievementId = GetAchievementId(1, nil, 1)
