+++
title = "GetCharIdForCompletedAchievement"
api_version = "101051"
category = "General"
+++

# GetCharIdForCompletedAchievement

Returns the ID of the character who completed the specified achievement.

## Signature

```lua
GetCharIdForCompletedAchievement(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| charId | id64 | The ID of the character who completed the achievement. |

## Example

```lua
local completeByCharId = GetCharIdForCompletedAchievement(achievementId)
if completeByCharId then
    local characterName = GetCharacterNameById(completeByCharId)
end
