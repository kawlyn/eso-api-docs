+++
title = "GetSkillLineExperienceRewardSkillLineId"
api_version = "101051"
category = "General"
+++

# GetSkillLineExperienceRewardSkillLineId

Retrieves the skill line ID associated with a specific skill line experience reward ID.

## Signature

```lua
GetSkillLineExperienceRewardSkillLineId(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the skill line experience reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line associated with the reward. |

## Example

```lua
local skillLineId = GetSkillLineExperienceRewardSkillLineId(rewardId)
