+++
title = "GetSkillAbilityLineRankNeededToUnlock"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityLineRankNeededToUnlock

Returns the rank required to unlock a specific skill ability line.

## Signature

```lua
GetSkillAbilityLineRankNeededToUnlock(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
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
| lineRankNeededToUnlock | luaindex | None |

## Example

```lua
local rank = GetSkillAbilityLineRankNeededToUnlock(SKILL_TYPE_ALCHEMY, 1, 1)
