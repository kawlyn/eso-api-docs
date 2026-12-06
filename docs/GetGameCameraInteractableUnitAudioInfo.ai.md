+++
title = "GetGameCameraInteractableUnitAudioInfo"
api_version = "101051"
category = "General"
+++

# GetGameCameraInteractableUnitAudioInfo

Returns audio model information for the unit currently looked at by the game camera.

## Signature

```lua
GetGameCameraInteractableUnitAudioInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| audioModelType | integer |  |
| audioModelMaterial | integer |  |
| audioModelSize | integer |  |

## Example

```lua
local audioModelType, audioModelMaterial, audioModelSize = GetGameCameraInteractableUnitAudioInfo()
