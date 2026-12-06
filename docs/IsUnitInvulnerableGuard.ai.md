+++
title = "IsUnitInvulnerableGuard"
api_version = "101051"
category = "General"
+++

# IsUnitInvulnerableGuard

Checks if the specified unit is an invulnerable guard.

## Signature

```lua
IsUnitInvulnerableGuard(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInvulnerableGuard | bool | True if the unit is an invulnerable guard, otherwise false. |

## Example

```lua
local unitTag = "player"
if IsUnitInvulnerableGuard(unitTag) then
    print("Unit is an invulnerable guard")
end
