+++
title = "HousingEditorGetPrecisionRotateUnits"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPrecisionRotateUnits

Gets the current precision rotation units in radians.

## Signature

```lua
HousingEditorGetPrecisionRotateUnits()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aRotationRadians | number | The current precision rotation units in radians. |

## Example

```lua
local currentUnits = zo_roundToNearest(math.deg(HousingEditorGetPrecisionRotateUnits()), 0.001)
