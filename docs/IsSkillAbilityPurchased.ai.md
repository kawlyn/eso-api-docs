+++
title = "IsSkillAbilityPurchased"
api_version = "101051"
category = "General"
+++

# IsSkillAbilityPurchased

Checks whether a specific skill ability is purchased by the player.

## Signature

```lua
IsSkillAbilityPurchased(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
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
| isPurchased | bool | True if the skill ability is purchased, false otherwise. |

## Example

```lua
local isPurchased = IsSkillAbilityPurchased(SKILL_TYPE_WEAPON, 1, 0)
