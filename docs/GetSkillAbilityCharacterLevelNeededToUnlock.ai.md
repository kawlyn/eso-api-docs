+++
title = "GetSkillAbilityCharacterLevelNeededToUnlock"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityCharacterLevelNeededToUnlock

Returns the character level required to unlock a specific skill ability.

## Signature

```lua
GetSkillAbilityCharacterLevelNeededToUnlock(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| levelNeededToUnlock | integer | The minimum character level required to unlock the skill. |

## Example

```lua
local levelNeeded = GetSkillAbilityCharacterLevelNeededToUnlock(SKILL_TYPE_COMBAT, 0, 0)
