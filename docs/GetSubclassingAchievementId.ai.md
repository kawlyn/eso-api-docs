+++
title = "GetSubclassingAchievementId"
api_version = "101051"
category = "General"
+++

# GetSubclassingAchievementId

Returns the achievement ID required to unlock subclassing.

## Signature

```lua
GetSubclassingAchievementId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID required to unlock subclassing. |

## Example

```lua
local achievementId = GetSubclassingAchievementId()
if IsAchievementComplete(achievementId) then
    -- Logic to handle unlocked subclassing
end
