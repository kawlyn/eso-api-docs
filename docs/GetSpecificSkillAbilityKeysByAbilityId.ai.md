+++
title = "GetSpecificSkillAbilityKeysByAbilityId"
api_version = "101051"
category = "General"
+++

# GetSpecificSkillAbilityKeysByAbilityId

Retrieves specific keys for a skill ability based on its ID.

## Signature

```lua
GetSpecificSkillAbilityKeysByAbilityId(integer abilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the skill ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the skill. |
| morphChoice | integer | The choice of morph. |
| rank | integer | The rank of the skill. |

## Example

No examples found in call sites.
