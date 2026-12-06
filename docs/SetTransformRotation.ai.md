+++
title = "SetTransformRotation"
api_version = "101051"
category = "General"
+++

# SetTransformRotation

Sets the rotation of a control in radians.

## Signature

```lua
SetTransformRotation(number xRadians, number yRadians, number zRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| xRadians | number | Rotation around the X-axis in radians. |
| yRadians | number | Rotation around the Y-axis in radians. |
| zRadians | number | Rotation around the Z-axis in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rotationXRadians, rotationYRadians, rotationZRadians = GetTributePatronTabIconTransformInfo(patronDraftId)
self.control:SetTransformRotation(rotationXRadians, rotationYRadians, rotationZRadians)
