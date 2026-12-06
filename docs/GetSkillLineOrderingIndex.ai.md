+++
title = "GetSkillLineOrderingIndex"
api_version = "101051"
category = "General"
+++

# GetSkillLineOrderingIndex

Retrieves the ordering index for a specific skill line based on its type and index.

## Signature

```lua
GetSkillLineOrderingIndex(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| orderingIndex | luaindex | The ordering index of the skill line. |

## Example

```lua
local orderingIndex = GetSkillLineOrderingIndex(skillType, skillLineIndex)
