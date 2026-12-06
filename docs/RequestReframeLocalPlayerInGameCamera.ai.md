+++
title = "RequestReframeLocalPlayerInGameCamera"
api_version = "101051"
category = "General"
+++

# RequestReframeLocalPlayerInGameCamera

Requests a reframe of the local player's game camera, typically used to restart framing logic when the player model is rebuilt.

## Signature

```lua
RequestReframeLocalPlayerInGameCamera()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
EVENT_MANAGER:RegisterForEvent("ZO_FramePlayerFragment", EVENT_LOCAL_PLAYER_MODEL_REBUILT, function() RequestReframeLocalPlayerInGameCamera() end)
