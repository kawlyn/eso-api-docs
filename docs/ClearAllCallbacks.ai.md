+++
title = "ClearAllCallbacks"
api_version = "101051"
category = "General"
+++

# ClearAllCallbacks

Removes all callback functions associated with an animation object.

## Signature

```lua
ClearAllCallbacks()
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
local animation = ANIMATION_MANAGER:CreateTimelineFromVirtual("MyAnimation", myControl)
animation:ClearAllCallbacks()
