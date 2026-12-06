+++
title = "GetDeltaOffsetX"
api_version = "101051"
category = "General"
+++

# GetDeltaOffsetX

Returns the horizontal offset delta of an animation.

## Signature

```lua
GetDeltaOffsetX()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaX | number | Returns the horizontal offset delta of the animation. |

## Example

```lua
local maximized = animation:GetDeltaOffsetX() >= 0
