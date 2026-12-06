+++
title = "GetAchievementRewardTitle"
api_version = "101051"
category = "General"
+++

# GetAchievementRewardTitle

Returns whether an achievement has a title reward and the name of that title.

## Signature

```lua
GetAchievementRewardTitle(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check for a title reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardOfType | bool | True if the achievement has a title reward, otherwise false. |
| titleName | string | The name of the title reward if one exists, otherwise an empty string. |

## Example

```lua
local hasRewardTitle, titleName = GetAchievementRewardTitle(achievementId)
if hasRewardTitle then
    print(titleName)
end
