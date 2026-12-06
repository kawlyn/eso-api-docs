+++
title = "IsInteractionCameraActive"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsInteractionCameraActive

Checks if the interaction camera is active to determine if action bar slots can be used.

## Signature

```lua
IsInteractionCameraActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | True if the interaction camera is active, otherwise false. |

## Example

```lua
local canUse = (not (IsGameCameraActive() or IsInteractionCameraActive() or IsProgrammableCameraActive()) or SCENE_MANAGER:IsShowing("hud")) and not IsUnitDead("player")
