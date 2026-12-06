+++
title = "GetProgressionSkillProgressionId"
api_version = "101051"
category = "General"
+++

# GetProgressionSkillProgressionId

Returns the progression ID for a specific skill based on its type, line index, and index.

## Signature

```lua
GetProgressionSkillProgressionId(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID for the skill. |

## Example

```lua
local progressionId = GetProgressionSkillProgressionId(SKILL_TYPE_MAGICKA, 1, 0)
