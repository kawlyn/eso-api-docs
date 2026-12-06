+++
title = "GetSkillLineXPInfo"
api_version = "101051"
category = "General"
+++

# GetSkillLineXPInfo

Retrieves the experience points required for the last rank, the next rank, and the current experience for a specified skill line.

## Signature

```lua
GetSkillLineXPInfo(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line to query. |
| skillLineIndex | luaindex | The index of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lastRankXP | integer | The experience points required to reach the last rank. |
| nextRankXP | integer | The experience points required to reach the next rank. |
| currentXP | integer | The current experience points earned. |

## Example

```lua
local lastRankXP, nextRankXP, currentXP = GetSkillLineXPInfo(SKILL_TYPE_ALCHEMY, 1)
