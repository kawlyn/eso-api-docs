+++
title = "IsGameCameraUIModeActive"
api_version = "101051"
category = "General"
+++

# IsGameCameraUIModeActive

Checks whether the game camera is currently in a UI mode.

## Signature

```lua
IsGameCameraUIModeActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| active | bool | True if the game camera is in a UI mode, otherwise false. |

## Example

```lua
if IsGameCameraActive() and not IsGameCameraUIModeActive() then
    -- Logic for camera interaction
end
