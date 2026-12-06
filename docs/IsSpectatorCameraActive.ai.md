+++
title = "IsSpectatorCameraActive"
api_version = "101051"
category = "General"
+++

# IsSpectatorCameraActive

Checks if the spectator camera is currently active.

## Signature

```lua
IsSpectatorCameraActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | None |

## Example

```lua
local isSpectatorCameraActive = IsSpectatorCameraActive()
if not isSpectatorCameraActive then
    -- Logic to close death recap
end
