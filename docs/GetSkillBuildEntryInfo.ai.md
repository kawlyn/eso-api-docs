+++
title = "GetSkillBuildEntryInfo"
api_version = "101051"
category = "General"
+++

# GetSkillBuildEntryInfo

Retrieves detailed information about a specific skill entry within a skill build.

## Signature

```lua
GetSkillBuildEntryInfo(*integer* _skillBuildId_, *luaindex* _skillBuildAbilityIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The ID of the skill build. |
| skillBuildAbilityIndex | luaindex | The index of the ability within the skill build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| abilityIndex | luaindex | The index of the ability. |
| isActiveAbility | bool | True if the ability is currently active. |
| morphChoice | integer | The choice of morph for the ability. |
| rank | integer | The current rank of the skill. |

## Example

```lua
local skillType, skillLineIndex, skillIndex, _, skillBuildMorphChoice, skillBuildRank = GetSkillBuildEntryInfo(skillBuildId, skillBuildAbilityIndex)
