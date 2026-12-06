+++
title = "GetNumPassiveSkillRanks"
api_version = "101051"
category = "General"
+++

# GetNumPassiveSkillRanks

Returns the number of ranks for a specific passive skill.

## Signature

```lua
GetNumPassiveSkillRanks(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRanks | integer | The number of ranks for the specified passive skill. |

## Example

```lua
local skillType, skillLineIndex = skillLineData:GetIndices()
self.numRanks = GetNumPassiveSkillRanks(skillType, skillLineIndex, skillIndex)
