+++
title = "GetNextAbilityMechanicFlag"
api_version = "101051"
category = "General"
+++

# GetNextAbilityMechanicFlag

Returns the next mechanic flag for a given ability ID, starting from a specified flag.

## Signature

```lua
GetNextAbilityMechanicFlag(*integer* _abilityId_, *[CombatMechanicFlags|#CombatMechanicFlags]:nilable* _lastMechanicFlag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| lastMechanicFlag | [CombatMechanicFlags|#CombatMechanicFlags]:nilable | The previous mechanic flag to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextMechanicFlag | [CombatMechanicFlags|#CombatMechanicFlags]:nilable | The next mechanic flag in the sequence, or nil if none exist. |

## Example

```lua
local function GetNextAbilityMechanicFlagIter(abilityId)
    return function(_, lastFlag)
        return GetNextAbilityMechanicFlag(abilityId, lastFlag)
    end
end
