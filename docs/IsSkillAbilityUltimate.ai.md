+++
title = "IsSkillAbilityUltimate"
api_version = "101051"
category = "General"
+++

# IsSkillAbilityUltimate

Determines whether a specific skill is an ultimate ability.

## Signature

```lua
IsSkillAbilityUltimate(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill (e.g., Active, Passive). |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill within the line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUltimate | bool | True if the skill is an ultimate, false otherwise. |

## Example

```lua
local skillType, skillLineIndex, skillIndex = 1, 0, 0
local isUltimate = IsSkillAbilityUltimate(skillType, skillLineIndex, skillIndex)
