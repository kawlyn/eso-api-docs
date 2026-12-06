+++
title = "IsUnitBeingResurrected"
api_version = "101051"
category = "General"
+++

# IsUnitBeingResurrected

Checks if the specified unit is currently being resurrected.

## Signature

```lua
IsUnitBeingResurrected(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBeingResurrected | bool | True if the unit is being resurrected, false otherwise. |

## Example

```lua
local isResurrecting = IsUnitBeingResurrected(unitTag)
