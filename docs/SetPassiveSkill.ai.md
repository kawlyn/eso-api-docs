+++
title = "SetPassiveSkill"
api_version = "101051"
category = "General"
+++

# SetPassiveSkill

Sets tooltip data for a passive skill, including its rank, progression, and available skill points.

## Signature

```lua
SetPassiveSkill(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *integer* _rank_, *integer* _purchasedToRank_, *integer* _numAvailableSkillPoints_, *bool* _showSkillPointCost_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |
| rank | integer | The current rank of the skill. |
| purchasedToRank | integer | The rank purchased to. |
| numAvailableSkillPoints | integer | The number of available skill points. |
| showSkillPointCost | bool | Whether to show the skill point cost. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
tooltip:SetPassiveSkill(skillType, skillLineIndex, skillIndex, self:GetRank(), currentRank, numAvailableSkillPoints, showSkillPointCost)
