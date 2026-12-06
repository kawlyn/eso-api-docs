+++
title = "ShouldAbilityShowAsUsableWithDuration"
api_version = "101051"
category = "General"
+++

# ShouldAbilityShowAsUsableWithDuration

Determines whether an ability should be displayed as usable based on duration-related constraints.

## Signature

```lua
ShouldAbilityShowAsUsableWithDuration(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| showAsUsable | bool | True if the ability should be shown as usable, false otherwise. |

## Example

```lua
local abilityId = 12345
if ShouldAbilityShowAsUsableWithDuration(abilityId) then
    print("Ability is usable")
end
