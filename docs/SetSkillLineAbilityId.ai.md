+++
title = "SetSkillLineAbilityId"
api_version = "101051"
category = "General"
+++

# SetSkillLineAbilityId

Sets the ability ID for a specific skill line and ability index, optionally specifying a morph choice.

## Signature

```lua
SetSkillLineAbilityId(*integer* _abilityId_, *[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillLineAbilityIndex_, *integer* _morphChoice_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to set. |
| skillType | [SkillType|#SkillType] | The type of skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillLineAbilityIndex | luaindex | The index of the ability within the skill line. |
| morphChoice | integer | The choice of morph (0 or 1). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
