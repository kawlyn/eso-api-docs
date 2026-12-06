+++
title = "GetRidingStats"
api_version = "101051"
category = "General"
+++

# GetRidingStats

Returns the current and maximum bonuses for inventory, stamina, and speed related to riding.

## Signature

```lua
GetRidingStats()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inventoryBonus | integer | Current inventory bonus for riding. |
| maxInventoryBonus | integer | Maximum inventory bonus for riding. |
| staminaBonus | integer | Current stamina bonus for riding. |
| maxStaminaBonus | integer | Maximum stamina bonus for riding. |
| speedBonus | integer | Current speed bonus for riding. |
| maxSpeedBonus | integer | Maximum speed bonus for riding. |

## Example

```lua
local inventoryBonus, maxInventoryBonus, staminaBonus, maxStaminaBonus, speedBonus, maxSpeedBonus = GetRidingStats()
