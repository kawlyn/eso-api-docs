+++
title = "GetProgressionSkillProgressionIndex"
api_version = "101051"
category = "General"
+++

# GetProgressionSkillProgressionIndex

Returns the progression index for a specific skill within a skill line and type.

## Signature

```lua
GetProgressionSkillProgressionIndex(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill (e.g., Weapon, Crafting). |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionIndex | luaindex:nilable | The progression index associated with the skill. |

## Example

No examples found in call sites.
