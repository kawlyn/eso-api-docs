+++
title = "GetSkillLineProgressionAbilityRank"
api_version = "101051"
category = "General"
+++

# GetSkillLineProgressionAbilityRank

Returns the rank of a specific skill line ability based on the provided skill type, indices, and morph choice.

## Signature

```lua
GetSkillLineProgressionAbilityRank(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *integer* _morphChoice_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the ability within the skill line. |
| morphChoice | integer | The morph choice (0 or 1). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The rank of the ability. |

## Example

No examples found in call sites.
