+++
title = "GetSkillLinePointCostMultiplier"
api_version = "101051"
category = "General"
+++

# GetSkillLinePointCostMultiplier

Returns the cost multiplier for a specific skill line based on the provided skill type and index.

## Signature

```lua
GetSkillLinePointCostMultiplier(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| multiplier | integer | The cost multiplier for the skill line. |

## Example

```lua
local multiplier = GetSkillLinePointCostMultiplier(SKILL_TYPE_ALCHEMY, 1)
