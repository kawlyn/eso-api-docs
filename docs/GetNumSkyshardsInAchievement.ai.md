+++
title = "GetNumSkyshardsInAchievement"
api_version = "101051"
category = "General"
+++

# GetNumSkyshardsInAchievement

Returns the number of skyshards associated with the specified achievement.

## Signature

```lua
GetNumSkyshardsInAchievement(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkyshards | integer | The number of skyshards contained in the achievement. |

## Example

```lua
if GetNumSkyshardsInAchievement(achievementId) > 0 then
    d("Achievement contains skyshards.")
end
