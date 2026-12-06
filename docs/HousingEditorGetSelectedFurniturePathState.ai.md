+++
title = "HousingEditorGetSelectedFurniturePathState"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedFurniturePathState

Returns the path state of the currently selected furniture item in the housing editor.

## Signature

```lua
HousingEditorGetSelectedFurniturePathState()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pathState | FurniturePathState | The path state of the currently selected furniture item. |

## Example

```lua
local pathState = HousingEditorGetSelectedFurniturePathState()
if pathState == HOUSING_FURNITURE_PATH_STATE_ON then
    ZO_CheckButton_SetChecked(control.checkBox)
else
    ZO_CheckButton_SetUnchecked(control.checkBox)
end
