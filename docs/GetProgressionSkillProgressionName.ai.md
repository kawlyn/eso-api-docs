+++
title = "GetProgressionSkillProgressionName"
api_version = "101051"
category = "General"
+++

# GetProgressionSkillProgressionName

Returns the name of the skill progression for the specified skill type, skill line, and skill index.

## Signature

```lua
GetProgressionSkillProgressionName(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill progression. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionName | string | The name of the skill progression. |

## Example

```lua
local skillType = SKILL_TYPE_ALCHEMY
local skillLineIndex = 1
local skillIndex = 1
local progressionName = GetProgressionSkillProgressionName(skillType, skillLineIndex, skillIndex)
print(progressionName)
