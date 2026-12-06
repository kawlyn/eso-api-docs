+++
title = "GetUnitStealthState"
api_version = "101051"
category = "General"
+++

# GetUnitStealthState

Returns the stealth state of a specific unit.

## Signature

```lua
GetUnitStealthState(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stealthState | integer | The stealth state of the unit. |

## Example

```lua
local stealthState = GetUnitStealthState("player")
