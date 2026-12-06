+++
title = "IsCraftedAbilitySkill"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilitySkill

Checks if the specified skill is a crafted ability.

## Signature

```lua
IsCraftedAbilitySkill(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCraftedAbility | bool | True if the skill is a crafted ability, false otherwise. |

## Example

```lua
local isCraftedAbility = IsCraftedAbilitySkill(skillType, skillLineIndex, skillIndex)
if isCraftedAbility then
    skillData = self.craftedActiveSkillMetaPool:AcquireObject()
end
