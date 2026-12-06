+++
title = "StartMapPinAnimation"
api_version = "101051"
category = "General"
+++

# StartMapPinAnimation

Starts an animation on a map pin timeline.

## Signature

```lua
StartMapPinAnimation(object animationTimeline, MapPinAnimationTarget animationTarget, ControlType limitToMapType, MapDisplayPinType pinType, integer param1, integer param2, integer param3, integer playOffset, bool ignoreBreadcrumbs)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationTimeline | object | The animation timeline object to animate. |
| animationTarget | [MapPinAnimationTarget|#MapPinAnimationTarget] | The target for the animation. |
| limitToMapType | [ControlType|#ControlType]:nilable | The control type to limit the animation to. |
| pinType | [MapDisplayPinType|#MapDisplayPinType] | The type of map pin. |
| param1 | integer | First parameter for the animation. |
| param2 | integer | Second parameter for the animation. |
| param3 | integer | Third parameter for the animation. |
| playOffset | integer | The offset at which to start playing the animation. |
| ignoreBreadcrumbs | bool | Whether to ignore breadcrumbs. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| played | bool | True if the animation started successfully, false otherwise. |

## Example

```lua
local animation, key = self.poiAnimationPool:AcquireObject()
if not StartMapPinAnimation(animation, PIN_ANIMATION_TARGET_MAP_ONLY, CT_COMPASS, pinType, zoneIndex - 1, poiIndex - 1) then
    self.poiAnimationPool:ReleaseObject(key)
else
    animation.key = key
end
