+++
title = "GetSkillAbilityIndicesFromCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetSkillAbilityIndicesFromCraftedAbilityId

Returns the skill type, skill line index, and skill index for a given crafted ability ID.

## Signature

```lua
GetSkillAbilityIndicesFromCraftedAbilityId(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | SkillType | The type of the skill line. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |

## Example

```lua
local skillType, skillLineIndex, skillIndex = GetSkillAbilityIndicesFromCraftedAbilityId(craftedAbilityId)
