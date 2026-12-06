+++
title = "GetSkillAbilityIndicesFromProgressionIndex"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityIndicesFromProgressionIndex

Resolves a progression index into its constituent skill type, skill line index, and skill index.

## Signature

```lua
GetSkillAbilityIndicesFromProgressionIndex(*luaindex* _progressionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionIndex | luaindex | The progression index to resolve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The skill type associated with the progression index. |
| skillLineIndex | luaindex | The skill line index associated with the progression index. |
| skillIndex | luaindex | The skill index associated with the progression index. |

## Example

```lua
local skillType, skillLineIndex, skillIndex = GetSkillAbilityIndicesFromProgressionIndex(progressionIndex)
local skillData = SKILLS_DATA_MANAGER:GetSkillDataByIndices(skillType, skillLineIndex, skillIndex)
if skillData then
    skillData:GetPointAllocator():Morph(morphSlot)
end
