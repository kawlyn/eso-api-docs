+++
title = "IsLevelUpRewardMilestoneForLevel"
api_version = "101051"
category = "General"
+++

# IsLevelUpRewardMilestoneForLevel

Checks if a specific level is a milestone for level-up rewards.

## Signature

```lua
IsLevelUpRewardMilestoneForLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRewardMilestone | bool | True if the level is a reward milestone, false otherwise. |

## Example

```lua
local nextRewardLevel = ZO_LEVEL_UP_REWARDS_MANAGER:GetUpcomingRewardLevel()
local isNextRewardLevelMilestone = IsLevelUpRewardMilestoneForLevel(nextRewardLevel)
if isNextRewardLevelMilestone then
    -- Handle milestone logic
end
