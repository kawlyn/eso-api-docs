+++
title = "SetCameraOptionsPreviewModeEnabled"
api_version = "101051"
category = "General"
+++

# SetCameraOptionsPreviewModeEnabled

Enables or disables a specific camera preview option.

## Signature

```lua
SetCameraOptionsPreviewEnabled(*bool* _enabled_, *[CameraOptionsPreview|#CameraOptionsPreview]* _option_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Determines whether the option is enabled or disabled. |
| option | [CameraOptionsPreview|#CameraOptionsPreview] | The specific camera preview option to toggle. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCameraOptionsPreviewModeEnabled(false, CAMERA_OPTIONS_PREVIEW_NONE)
