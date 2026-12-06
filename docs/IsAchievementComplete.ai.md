+++
title = "IsAchievementComplete"
api_version = "101051"
category = "General"
+++

# IsAchievementComplete

Checks whether the achievement with the specified ID is completed.

## Signature

```lua
IsAchievementComplete(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| completed | bool | Returns `true` if the achievement is completed, otherwise `false`. |

## Example

```lua
local achievementId = 12345
local isComplete = IsAchievementComplete(achievementId)
if isComplete then
    print("Achievement is complete.")
end
