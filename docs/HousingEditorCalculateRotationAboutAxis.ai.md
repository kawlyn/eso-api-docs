+++
title = "HousingEditorCalculateRotationAboutAxis"
api_version = "101051"
category = "General"
+++

# HousingEditorCalculateRotationAboutAxis

Calculates the final rotation angles (pitch, yaw, roll) around a specified axis based on an offset and initial rotation values.

## Signature

```lua
HousingEditorCalculateRotationAboutAxis(*[AxisTypes|#AxisTypes]* _aAxis_, *number* _aOffsetRadians_, *number* _aInitialPitchRadians_, *number* _aInitialYawRadians_, *number* _aInitialRollRadians_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aAxis | [AxisTypes|#AxisTypes] | The axis about which to calculate the rotation. |
| aOffsetRadians | number | The offset angle in radians to apply to the rotation. |
| aInitialPitchRadians | number | The initial pitch angle in radians. |
| aInitialYawRadians | number | The initial yaw angle in radians. |
| aInitialRollRadians | number | The initial roll angle in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pitchRadians | number | The resulting pitch angle in radians. |
| yawRadians | number | The resulting yaw angle in radians. |
| rollRadians | number | The resulting roll angle in radians. |

## Example

```lua
HousingEditorAdjustSelectedObjectRotation(HousingEditorCalculateRotationAboutAxis(offsetAxis, normalizedOffsetRadians, self.focusInitialPitch, self.focusInitialYaw, self.focusInitialRoll))
