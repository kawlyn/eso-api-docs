+++
title = "GetAchievementRewardDye"
api_version = "101051"
category = "General"
+++

# GetAchievementRewardDye

Retrieves information about a dye reward associated with a specific achievement.

## Signature

```lua
GetAchievementRewardDye(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check for a dye reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardOfType | bool | A boolean indicating whether the achievement has a dye reward. |
| dyeId | integer | The ID of the dye reward if one exists. |

## Example

```lua
local hasRewardDye, dyeId = GetAchievementRewardDye(achievementId)
if hasRewardDye then
    -- Handle dye reward logic
end
