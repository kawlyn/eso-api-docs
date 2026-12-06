+++
title = "GetAnimationManager"
api_version = "101051"
category = "General"
+++

# GetAnimationManager

Returns the global animation manager object used to create timelines from virtual animation definitions.

## Signature

```lua
GetAnimationManager()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animationManager | object | The global animation manager object used to create timelines from virtual animation definitions. |

## Example

```lua
local animationManager = GetAnimationManager()
local timeline = animationManager:CreateTimelineFromVirtual("SpinnerFadeAnimation", control)
