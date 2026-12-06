+++
title = "GetSkillLineId"
api_version = "101051"
category = "General"
+++

# GetSkillLineId

Returns the unique identifier for a specific skill line based on the provided skill type and index.

## Signature

```lua
GetSkillLineId(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line within the specified type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The unique identifier for the skill line. |

## Example

```lua
local skillType = SKILL_TYPE_COMBAT
local skillLineIndex = 1
local skillLineId = GetSkillLineId(skillType, skillLineIndex)
