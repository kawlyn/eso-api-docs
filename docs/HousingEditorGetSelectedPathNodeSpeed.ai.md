+++
title = "HousingEditorGetSelectedPathNodeSpeed"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedPathNodeSpeed

Returns the movement speed of the currently selected path node in the housing editor.

## Signature

```lua
HousingEditorGetSelectedPathNodeSpeed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| movementSpeed | HousingPathMovementSpeed | The movement speed of the selected path node. |

## Example

```lua
local speed = HousingEditorGetSelectedPathNodeSpeed()
local speedString = GetString("SI_HOUSINGPATHMOVEMENTSPEED", speed)
print(speedString)
