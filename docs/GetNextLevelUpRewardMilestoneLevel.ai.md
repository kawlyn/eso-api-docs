+++
title = "GetNextLevelUpRewardMilestoneLevel"
api_version = "101051"
category = "General"
+++

# GetNextLevelUpRewardMilestoneLevel

Returns the next milestone level for level-up rewards.

## Signature

```lua
GetNextLevelUpRewardMilestoneLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneLevel | integer:nilable | The next milestone level for level-up rewards. |

## Example

```lua
local nextMilestoneRewardLevel = GetNextLevelUpRewardMilestoneLevel()
if nextMilestoneRewardLevel then
    print("Next milestone level is: " .. nextMilestoneRewardLevel)
end
