+++
title = "GetActiveWeaponPairInfo"
api_version = "101051"
category = "General"
+++

# GetActiveWeaponPairInfo

Returns the currently active weapon pair and whether the weapon swap is locked.

## Signature

```lua
GetActiveWeaponPairInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activeWeaponPair | ActiveWeaponPair | The currently active weapon pair. |
| locked | bool | Whether the weapon swap is locked. |

## Example

```lua
local activeWeaponPair, locked = GetActiveWeaponPairInfo()
if activeWeaponPair == ACTIVE_WEAPON_PAIR_MAIN then
    -- Logic for main weapon
end
