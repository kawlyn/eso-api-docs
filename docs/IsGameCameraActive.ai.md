+++
title = "IsGameCameraActive"
api_version = "101051"
category = "General"
+++

# IsGameCameraActive

Determines whether the game camera is currently active.

## Signature

```lua
IsGameCameraActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | True if the game camera is active, otherwise false. |

## Example

```lua
if IsGameCameraActive() then
    -- Logic to execute when the game camera is active
end
