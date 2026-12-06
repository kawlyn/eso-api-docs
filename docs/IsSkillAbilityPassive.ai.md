+++
title = "IsSkillAbilityPassive"
api_version = "101051"
category = "General"
+++

# IsSkillAbilityPassive

Checks if a specific skill ability is a passive ability.

## Signature

```lua
IsSkillAbilityPassive(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | SkillType | The type of skill (e.g., Combat, Crafting). |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific skill ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassive | bool | True if the skill is a passive ability, false otherwise. |

## Example

```lua
local isPassive = IsSkillAbilityPassive(skillType, skillLineIndex, skillIndex)
