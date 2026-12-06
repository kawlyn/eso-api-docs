+++
title = "IsUnitInCombat"
api_version = "101051"
category = "General"
+++

# IsUnitInCombat

Checks if the specified unit is currently in combat.

## Signature

```lua
IsUnitInCombat(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for combat status. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInCombat | bool | True if the unit is in combat, false otherwise. |

## Example

```lua
local inCombat = IsUnitInCombat("player")
