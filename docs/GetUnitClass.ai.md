+++
title = "GetUnitClass"
api_version = "101051"
category = "General"
+++

# GetUnitClass

Returns the class name of the specified unit.

## Signature

```lua
GetUnitClass(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit whose class is being retrieved. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| className | string | The name of the unit's class. |

## Example

```lua
local unitClass = GetUnitClass("player")
