+++
title = "GetTrackedAchievement"
api_version = "101051"
category = "General"
+++

# GetTrackedAchievement

Returns the ID of the currently tracked achievement and the index of the criterion being tracked.

## Signature

```lua
GetTrackedAchievement()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the currently tracked achievement. |
| criterionIndex | luaindex:nilable | The index of the criterion being tracked, or nil if the achievement itself is tracked. |

## Example

```lua
local achievementId, criterionIndex = GetTrackedAchievement()
if achievementId > 0 then
    local achievementName = GetAchievementName(achievementId)
    print(achievementName)
end
