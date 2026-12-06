+++
title = "GetUnitEffectiveLevel"
api_version = "101051"
category = "General"
+++

# GetUnitEffectiveLevel

Returns the effective level of the specified unit.

## Signature

```lua
GetUnitEffectiveLevel(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The effective level of the unit. |

## Example

```lua
local level = GetUnitEffectiveLevel("player")
