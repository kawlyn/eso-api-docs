+++
title = "SetActiveSkill"
api_version = "101051"
category = "General"
+++

# SetActiveSkill

Sets the active skill information on a tooltip.

## Signature

```lua
SetActiveSkill(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *[MorphSlot|#MorphSlot]* _morphSlot_, *bool* _isPurchased_, *bool* _isAdvised_, *bool* _isBadMorph_, *integer* _numAvailableSkillPoints_, *bool* _showSkillPointCost_, *bool* _showUpgradeText_, *bool* _showAdvised_, *bool* _showBadMorph_, *integer:nilable* _overrideRank_, *integer:nilable* _overrideAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot of the skill. |
| isPurchased | bool | Whether the skill is purchased. |
| isAdvised | bool | Whether the skill is advised. |
| isBadMorph | bool | Whether the morph is considered bad. |
| numAvailableSkillPoints | integer | The number of available skill points. |
| showSkillPointCost | bool | Whether to show the skill point cost. |
| showUpgradeText | bool | Whether to show the upgrade text. |
| showAdvised | bool | Whether to show the advised status. |
| showBadMorph | bool | Whether to show the bad morph status. |
| overrideRank | integer:nilable | Optional rank override. |
| overrideAbilityId | integer:nilable | Optional ability ID override. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local skillType, skillLineIndex, skillIndex = self:GetIndices()
local isPurchased = self:GetSkillData():GetPointAllocator():IsPurchased()
local numAvailableSkillPoints = SKILL_POINT_ALLOCATION_MANAGER:GetAvailableSkillPoints()
tooltip:SetActiveSkill(skillType, skillLineIndex, skillIndex, self:GetMorphSlot(), isPurchased, self:IsAdvised(), self:IsBadMorph(), numAvailableSkillPoints, showSkillPointCost, showUpgradeText, showAdvised, showBadMorph, overrideRank, overrideAbilityId)
