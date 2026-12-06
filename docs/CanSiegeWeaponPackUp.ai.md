+++
title = "CanSiegeWeaponPackUp"
api_version = "101051"
category = "General"
+++

# CanSiegeWeaponPackUp

Determines whether a siege weapon can be packed up and returns a boolean value.

## Signature

```lua
CanSiegeWeaponPackUp()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPackup | bool | True if the siege weapon can be packed up, otherwise false. |

## Example

```lua
visible = function() return CanSiegeWeaponPackUp() end
