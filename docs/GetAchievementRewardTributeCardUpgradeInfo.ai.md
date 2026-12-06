+++
title = "GetAchievementRewardTributeCardUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetAchievementRewardTributeCardUpgradeInfo

Returns information about a tribute card upgrade reward associated with the specified achievement ID.

## Signature

```lua
GetAchievementRewardTributeCardUpgradeInfo(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check for a tribute card upgrade reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardOfType | bool | Indicates whether the achievement has a tribute card upgrade reward. |
| tributePatronId | integer | The ID of the tribute patron associated with the upgrade. |
| tributeCardIndex | luaindex | The index of the tribute card. |

## Example

```lua
local hasRewardTributeCardUpgrade, tributePatronId, tributeCardIndex = GetAchievementRewardTributeCardUpgradeInfo(achievementId)
if hasRewardTributeCardUpgrade then
    self:AddTributeCardUpgradeReward(tributePatronId, tributeCardIndex, completed)
end
