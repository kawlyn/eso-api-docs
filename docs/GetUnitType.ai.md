+++
title = "GetUnitType"
api_version = "101051"
category = "General"
+++

# GetUnitType

Returns the type of the specified unit.

## Signature

```lua
GetUnitType(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | integer | The type of the unit. |

## Example

```lua
local unitType = GetUnitType(unitTag)
