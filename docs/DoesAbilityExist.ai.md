+++
title = "DoesAbilityExist"
api_version = "101051"
category = "General"
+++

# DoesAbilityExist

Checks if the specified ability ID is valid.

## Signature

```lua
DoesAbilityExist(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| exists | bool | True if the ability ID is valid, false otherwise. |

## Example

```lua
if DoesAbilityExist(abilityId) then
    contentDescription = GetAbilityEffectDescription(buffSlot)
end
