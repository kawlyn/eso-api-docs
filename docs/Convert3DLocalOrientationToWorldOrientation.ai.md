+++
title = "Convert3DLocalOrientationToWorldOrientation"
api_version = "101051"
category = "General"
+++

# Convert3DLocalOrientationToWorldOrientation

Converts local orientation angles to world orientation angles.

## Signature

```lua
Convert3DLocalOrientationToWorldOrientation(*number* _localPitch_, *number* _localYaw_, *number* _localRoll_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| localPitch | number |  |
| localYaw | number |  |
| localRoll | number |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldPitch | number |  |
| worldYaw | number |  |
| worldRoll | number |  |

## Example

```lua
local worldPitchRadians, worldYawRadians, worldRollRadians = control:Convert3DLocalOrientationToWorldOrientation(0, 0, 0)
