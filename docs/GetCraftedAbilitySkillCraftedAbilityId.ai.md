+++
title = "GetCraftedAbilitySkillCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilitySkillCraftedAbilityId

Returns the ID of the crafted ability for the specified skill type, skill line, and skill indices.

## Signature

```lua
GetCraftedAbilitySkillCraftedAbilityId(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Example

```lua
local craftedAbilityId = GetCraftedAbilitySkillCraftedAbilityId(skillType, skillLineIndex, skillIndex)
