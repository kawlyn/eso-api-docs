+++
title = "GetSkillAbilityUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityUpgradeInfo

Returns the current and maximum upgrade levels for a specific skill ability.

## Signature

```lua
GetSkillAbilityUpgradeInfo(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | None |
| skillLineIndex | luaindex | None |
| skillIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentUpgradeLevel | integer:nilable | None |
| maxUpgradeLevel | integer:nilable | None |

## Example

```lua
local currentLevel, maxLevel = GetSkillAbilityUpgradeInfo(SKILL_TYPE_MORPH, 1, 1)
