+++
title = "HousingEditorSetPlacementType"
api_version = "101051"
category = "General"
+++

# HousingEditorSetPlacementType

Sets the current placement mode for the housing editor.

## Signature

```lua
HousingEditorSetPlacementType(*[HousingEditorPlacementType|#HousingEditorPlacementType]* _placementType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| placementType | [HousingEditorPlacementType|#HousingEditorPlacementType] | Sets the placement mode for the housing editor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HousingEditorSetPlacementType(HOUSING_EDITOR_PLACEMENT_TYPE_PRECISION)
