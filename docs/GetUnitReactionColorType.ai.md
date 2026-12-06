+++
title = "GetUnitReactionColorType"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetUnitReactionColorType

Returns the reaction color type for a specified unit, used to determine the appropriate color for UI elements.

## Signature

```lua
GetUnitReactionColorType(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The tag of the unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reactionColorType | UnitReactionColor | The reaction color type for the specified unit. |

## Example

```lua
local colorType = GetUnitReactionColorType("player")
