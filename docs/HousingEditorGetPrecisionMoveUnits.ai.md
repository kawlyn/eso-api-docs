+++
title = "HousingEditorGetPrecisionMoveUnits"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPrecisionMoveUnits

Gets the current precision move units in centimeters.

## Signature

```lua
HousingEditorGetPrecisionMoveUnits()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aMovementCentimeters | integer | The current precision move units in centimeters. |

## Example

```lua
local currentUnits = HousingEditorGetPrecisionMoveUnits()
