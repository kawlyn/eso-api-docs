+++
title = "IsUnitDead"
api_version = "101051"
category = "General"
+++

# IsUnitDead

Checks if the specified unit is dead.

## Signature

```lua
IsUnitDead(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDead | bool | True if the unit is dead, false otherwise. |

## Example

```lua
local isDead = IsUnitDead("player")
