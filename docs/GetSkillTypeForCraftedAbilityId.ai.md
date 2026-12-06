+++
title = "GetSkillTypeForCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetSkillTypeForCraftedAbilityId

Returns the skill type associated with a specific crafted ability ID.

## Signature

```lua
GetSkillTypeForCraftedAbilityId(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The skill type associated with the crafted ability. |

## Example

```lua
local skillType = GetSkillTypeForCraftedAbilityId(craftedAbilityId)
