+++
title = "GetAchievementRewardCollectible"
api_version = "101051"
category = "Collectibles"
+++

# GetAchievementRewardCollectible

Retrieves information about a collectible reward associated with a specific achievement.

## Signature

```lua
GetAchievementRewardCollectible(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check for a collectible reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardOfType | bool | True if the achievement has a collectible reward, otherwise false. |
| collectibleId | integer | The ID of the collectible reward if one exists. |

## Example

```lua
local hasRewardCollectible, collectibleId = GetAchievementRewardCollectible(achievementId)
if hasRewardCollectible then
    -- Logic to handle the collectible reward
end
