+++
title = "GetSkillLineRankXPExtents"
api_version = "101051"
category = "General"
+++

# GetSkillLineRankXPExtents

Retrieves the starting and next rank experience thresholds for a specific skill line rank.

## Signature

```lua
GetSkillLineRankXPExtents(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | None |
| skillLineIndex | luaindex | None |
| rank | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startXP | integer:nilable | None |
| nextRankStartXP | integer:nilable | None |

## Example

```lua
local rankStartXP, nextRankStartXP = GetSkillLineRankXPExtents(skillType, skillLineIndex, rank)
