+++
title = "GetHousingEditorConstants"
api_version = "101051"
category = "General"
+++

# GetHousingEditorConstants

Retrieves constants used for housing editor movement and rotation logic.

## Signature

```lua
GetHousingEditorConstants()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pushSpeedPerSecond | number | The speed at which objects are pushed. |
| rotationStepSizeRadians | number | The size of rotation steps in radians. |
| numTicksPerSecondForRotationChange | integer | The number of ticks per second for rotation changes. |

## Example

```lua
local pushSpeed, rotationStep, tickRate = GetHousingEditorConstants()
