+++
title = "GetAbilityTargetDescription"
api_version = "101051"
category = "General"
+++

# GetAbilityTargetDescription

Retrieves the target description for a specific ability, optionally overriding the rank or using a specific caster unit tag.

## Signature

```lua
GetAbilityTargetDescription(abilityId, overrideRank, casterUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| overrideRank | integer:nilable | The rank to override the ability's rank with. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetDescription | string:nilable | The target description string, or nil if no description exists. |

## Example

```lua
local abilityId = 12345
local overrideRank = 1
local casterUnitTag = "player"
local targetDescription = GetAbilityTargetDescription(abilityId, overrideRank, casterUnitTag)
if targetDescription and targetDescription ~= "" then
    print(targetDescription)
end
