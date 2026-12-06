+++
title = "GetSpecificSkillAbilityInfo"
api_version = "101051"
category = "General"
+++

# GetSpecificSkillAbilityInfo

Retrieves the ability ID and unlock requirements for a specific skill, skill line, and rank.

## Signature

```lua
GetSpecificSkillAbilityInfo(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *integer* _morphChoice_, *integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |
| morphChoice | integer | The morph slot. |
| rank | integer | The rank of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| skillLineRankNeeded | luaindex | The rank needed in the skill line to unlock the ability. |
| characterLevelNeeded | integer | The character level needed to unlock the ability. |

## Example

```lua
local skillType, skillLineIndex, skillIndex = skillData:GetIndices()
local rank = 1
local abilityId, lineRankNeededToUnlock, characterLevelNeededToUnlock = GetSpecificSkillAbilityInfo(skillType, skillLineIndex, skillIndex, MORPH_SLOT_BASE, rank)
