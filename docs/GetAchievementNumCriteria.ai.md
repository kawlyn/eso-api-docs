+++
title = "GetAchievementNumCriteria"
api_version = "101051"
category = "General"
+++

# GetAchievementNumCriteria

Returns the number of criteria associated with the specified achievement.

## Signature

```lua
GetAchievementNumCriteria(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCriteria | integer | The number of criteria for the achievement. |

## Example

```lua
local numCriteria = GetAchievementNumCriteria(achievementId)
if numCriteria == 1 then
    -- Do not show a single checkbox.
end
