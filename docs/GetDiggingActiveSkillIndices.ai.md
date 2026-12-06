+++
title = "GetDiggingActiveSkillIndices"
api_version = "101051"
category = "General"
+++

# GetDiggingActiveSkillIndices

Returns the skill type, skill line index, and skill index for a digging active skill.

## Signature

```lua
GetDiggingActiveSkillIndices(*[DiggingActiveSkills|#DiggingActiveSkills]* _diggingActiveSkill_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingActiveSkill | DiggingActiveSkills | The digging active skill to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | SkillType | The type of the skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Example

```lua
local skillType, skillLineIndex, skillIndex = GetDiggingActiveSkillIndices(skill)
