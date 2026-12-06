+++
title = "IsUnitAttackable"
api_version = "101051"
category = "General"
+++

# IsUnitAttackable

Checks whether a specified unit is attackable.

## Signature

```lua
IsUnitAttackable(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| attackable | bool | True if the unit is attackable, false otherwise. |

## Example

```lua
if IsUnitAttackable("reticleover") then
    -- Logic for attackable unit
end
