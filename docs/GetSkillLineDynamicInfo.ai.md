+++
title = "GetSkillLineDynamicInfo"
api_version = "101051"
category = "General"
+++

# GetSkillLineDynamicInfo

Retrieves dynamic information for a specific skill line, including rank, active status, and discovery state.

## Signature

```lua
GetSkillLineDynamicInfo(skillType, skillLineIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line to query. |
| skillLineIndex | luaindex | The index of the skill line to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The current rank of the skill line. |
| isAdvised | bool | True if the skill line is advised. |
| isActive | bool | True if the skill line is active. |
| isDiscovered | bool | True if the skill line is discovered. |
| isAccountSkill | bool | True if the skill line is an account skill. |
| isInTraining | bool | True if the skill line is in training. |
| isClassMastery | bool | True if the skill line is a class mastery. |

## Example

```lua
local rank, isAdvised, isActive, isDiscovered, isAccountSkill, isInTraining, isClassMastery = GetSkillLineDynamicInfo(SkillType.Alchemy, 1)
