+++
title = "GetAbilityFrequencyMS"
api_version = "101051"
category = "General"
+++

# GetAbilityFrequencyMS

Returns the frequency of a cost-over-time ability in milliseconds.

## Signature

```lua
GetAbilityFrequencyMS(*integer* _abilityId_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frequencyMS | integer:nilable | The frequency of the ability in milliseconds. |

## Example

```lua
local frequencyMS = GetAbilityFrequencyMS(costAbility, "player")
if frequencyMS == 0 then
    return
end
