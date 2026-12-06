+++
title = "SetPreviewInEmptyWorld"
api_version = "101051"
category = "General"
+++

# SetPreviewInEmptyWorld

Sets whether the item preview is shown in an empty world.

## Signature

```lua
SetPreviewInEmptyWorld(*number* _sunlightAzimuthRadians_, *number* _sunlightAltitudeRadians_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sunlightAzimuthRadians | number | None |
| sunlightAltitudeRadians | number | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
itemPreviewObject:SetPreviewInEmptyWorld(options.previewInEmptyWorld)
```
