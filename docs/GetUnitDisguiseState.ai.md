+++
title = "GetUnitDisguiseState"
api_version = "101051"
category = "General"
+++

# GetUnitDisguiseState

Returns the integer disguise state of the specified unit.

## Signature

```lua
GetUnitDisguiseState(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disguiseState | integer | The disguise state of the unit. |

## Example

```lua
local state = GetUnitDisguiseState("player")
