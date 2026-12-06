+++
title = "HousingEditorSetPrecisionMoveUnits"
api_version = "101051"
category = "General"
+++

# HousingEditorSetPrecisionMoveUnits

Sets the precision movement units in centimeters for the housing editor HUD.

## Signature

```lua
HousingEditorSetPrecisionMoveUnits(*integer* _aMovementCentimeters_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aMovementCentimeters | integer | The movement distance in centimeters. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HousingEditorSetPrecisionMoveUnits(self.savedOptions.moveUnitsCentimeters)
