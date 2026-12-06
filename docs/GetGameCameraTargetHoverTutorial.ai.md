+++
title = "GetGameCameraTargetHoverTutorial"
api_version = "101051"
category = "General"
+++

# GetGameCameraTargetHoverTutorial

Returns the tutorial trigger associated with the currently hovered target in the game camera.

## Signature

```lua
GetGameCameraTargetHoverTutorial()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialType | TutorialTrigger | The tutorial trigger associated with the currently hovered target. |

## Example

```lua
local tutorialType = GetGameCameraTargetHoverTutorial()
self:HandleDelayedTutorial(tutorialType, currentFrameTimeSeconds)
