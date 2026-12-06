+++
title = "GetSkillAbilityInfo"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityInfo

Returns information about a specific skill ability, including its name, texture, ranks, and purchase status.

## Signature

```lua
GetSkillAbilityInfo(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | SkillType|#SkillType | None |
| skillLineIndex | luaindex | None |
| skillIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | None |
| texture | textureName | None |
| earnedRank | luaindex | None |
| passive | bool | None |
| ultimate | bool | None |
| purchased | bool | None |
| progressionIndex | luaindex:nilable | None |
| rank | integer | None |

## Example

No examples found in call sites.
