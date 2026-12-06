+++
title = "GetSkillLineClassId"
api_version = "101051"
category = "General"
+++

# GetSkillLineClassId

Returns the class ID associated with a specific skill line index for a given skill type.

## Signature

```lua
GetSkillLineClassId(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line to query. |
| skillLineIndex | luaindex | The index of the skill line within the specified skill type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class associated with the skill line. |

## Example

```lua
local classId = GetSkillLineClassId(SKILL_TYPE_CLASS, 1)
