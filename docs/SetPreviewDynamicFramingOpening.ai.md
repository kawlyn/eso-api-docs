+++
title = "SetPreviewDynamicFramingOpening"
api_version = "101051"
category = "General"
+++

# SetPreviewDynamicFramingOpening

Sets the dimensions and angle of the opening for the preview dynamic framing.

## Signature

```lua
SetPreviewDynamicFramingOpening(number openingWidthUI, number openingHeightUI, number cameraAngleRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| openingWidthUI | number | The width of the opening in UI units. |
| openingHeightUI | number | The height of the opening in UI units. |
| cameraAngleRadians | number | The camera angle in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetPreviewDynamicFramingOpening(openingWidth, openingHeight, DYNAMIC_FRAMING_ANGLE_RADIANS)
