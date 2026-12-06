+++
title = "LockCameraRotation"
api_version = "101051"
category = "General"
+++

# LockCameraRotation

Locks or unlocks the camera rotation. Pass `true` to lock the camera, or `false` to unlock it.

## Signature

```lua
LockCameraRotation(*bool* _locked_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locked | bool | Determines whether to lock the camera rotation. `true` locks the rotation, `false` unlocks it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
LockCameraRotation(true)
