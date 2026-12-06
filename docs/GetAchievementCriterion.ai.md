+++
title = "GetAchievementCriterion"
api_version = "101051"
category = "General"
+++

# GetAchievementCriterion

Returns the description, number of completed criteria, and number of required criteria for a specific achievement criterion index.

## Signature

```lua
GetAchievementCriterion(*integer* _achievementId_, *luaindex* _criterionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement containing the criterion. |
| criterionIndex | luaindex | The index of the specific criterion within the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The text description of the criterion. |
| numCompleted | integer | The number of completed criteria. |
| numRequired | integer | The number of required criteria. |

## Example

```lua
local description, numCompleted, numRequired = GetAchievementCriterion(12345, 1)
if numCompleted == numRequired then
    print("Criterion completed: " .. description)
end
