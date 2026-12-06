+++
title = "IsProgrammableCameraActive"
api_version = "101051"
category = "General"
+++

# IsProgrammableCameraActive

Returns a boolean indicating whether the camera is currently in a programmable state.

## Signature

```lua
IsProgrammableCameraActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | Indicates whether the camera is programmable. |

## Example

```lua
if not IsProgrammableCameraActive() then
    -- Logic for when camera is not programmable
end
