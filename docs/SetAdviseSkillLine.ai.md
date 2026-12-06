+++
title = "SetAdviseSkillLine"
api_version = "101051"
category = "General"
+++

# SetAdviseSkillLine

Sets the advised state of a specific skill line.

## Signature

```lua
SetAdviseSkillLine(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *bool* _advise_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| advise | bool | Whether the skill line is advised. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetAdviseSkillLine(SKILL_TYPE_COMBAT, 0, true)
