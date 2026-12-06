+++
title = "IsAbilityPassive"
api_version = "101051"
category = "General"
+++

# IsAbilityPassive

Determines whether the specified ability is a passive ability.

## Signature

```lua
IsAbilityPassive(abilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassive | bool | True if the ability is passive, false otherwise. |

## Example

```lua
if not IsAbilityPassive(abilityId) then
    self:AddAbilityStats(abilityId)
end
