+++
title = "SetFrameLocalPlayerInGameCamera"
api_version = "101051"
category = "General"
+++

# SetFrameLocalPlayerInGameCamera

Controls whether the local player is rendered in the game camera.

## Signature

```lua
SetFrameLocalPlayerInGameCamera(bool enabled)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Whether to enable or disable the local player in the game camera. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local cameraPreviewMode = true
if SetFrameLocalPlayerInGameCamera then
    SetFrameLocalPlayerInGameCamera(not cameraPreviewMode)
end
