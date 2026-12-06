+++
title = "GetUpgradeSkillHighestRankAvailableAtSkillLineRank"
api_version = "101051"
category = "General"
+++

# GetUpgradeSkillHighestRankAvailableAtSkillLineRank

Returns the highest upgrade skill rank available for a specific skill line rank.

## Signature

```lua
GetUpgradeSkillHighestRankAvailableAtSkillLineRank(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *luaindex* _skillLineRank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |
| skillLineRank | luaindex | The rank of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| availableSkillRank | integer:nilable | The highest available upgrade skill rank, or nil if none are available. |

## Example

No examples found in call sites.
