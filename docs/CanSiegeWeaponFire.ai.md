+++
title = "CanSiegeWeaponFire"
api_version = "101051"
category = "General"
+++

# CanSiegeWeaponFire

Determines whether a siege weapon can currently fire.

## Signature

```lua
CanSiegeWeaponFire()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canFire | bool | True if the siege weapon can fire, otherwise false. |

## Example

```lua
local canFire = CanSiegeWeaponFire()
if canFire then
    SiegeWeaponFire()
end
