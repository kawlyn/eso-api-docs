+++
title = "HousingEditorAdjustSelectedObjectRotation"
api_version = "101051"
category = "General"
+++

# HousingEditorAdjustSelectedObjectRotation

Adjusts the rotation of the selected object in the housing editor.

## Signature

```lua
HousingEditorAdjustSelectedObjectRotation(number aPitchRadians, number aYawRadians, number aRollRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aPitchRadians | number | Pitch rotation in radians. |
| aYawRadians | number | Yaw rotation in radians. |
| aRollRadians | number | Roll rotation in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HousingEditorAdjustSelectedObjectRotation(HousingEditorCalculateRotationAboutAxis(offsetAxis, normalizedOffsetRadians, self.focusInitialPitch, self.focusInitialYaw, self.focusInitialRoll))
