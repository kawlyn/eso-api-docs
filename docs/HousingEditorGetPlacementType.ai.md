+++
title = "HousingEditorGetPlacementType"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPlacementType

Returns the current placement type used in the housing editor.

## Signature

```lua
HousingEditorGetPlacementType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| placementType | HousingEditorPlacementType | The current placement type of the housing editor. |

## Example

```lua
local currentPlacementType = HousingEditorGetPlacementType()
if currentPlacementType == HOUSING_EDITOR_PLACEMENT_TYPE_PRECISION then
    -- Handle precision editing
end
