+++
title = "IsAbilityDurationToggled"
api_version = "101051"
category = "General"
+++

# IsAbilityDurationToggled

Checks whether the duration of a specific ability is currently toggled for a caster.

## Signature

```lua
IsAbilityDurationToggled(*integer* _abilityId_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAbilityDurationToggled | bool:nilable | True if the ability duration is toggled, nil if not applicable. |

## Example

```lua
local isAbilityDurationToggled = IsAbilityDurationToggled(abilityId, overrideCasterUnitTag)
if isAbilityDurationToggled then
    durationValue = GetString(SI_ABILITY_TOOLTIP_TOGGLE_DURATION)
end
