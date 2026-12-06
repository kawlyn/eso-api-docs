+++
title = "GetUnitPower"
api_version = "101051"
category = "General"
+++

# GetUnitPower

Retrieves the current, maximum, and effective maximum values for a specific power type of a given unit.

## Signature

```lua
GetUnitPower(string _unitTag_, [CombatMechanicFlags|#CombatMechanicFlags] _powerType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag identifying the unit to query. |
| powerType | [CombatMechanicFlags|#CombatMechanicFlags] | The power type to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current amount of the specified power. |
| max | integer | The maximum amount of the specified power. |
| effectiveMax | integer | The effective maximum amount of the specified power. |

## Example

```lua
local current, max, effectiveMax = GetUnitPower("player", COMBAT_MECHANIC_FLAGS_HEALTH)
