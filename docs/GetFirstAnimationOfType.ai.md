+++
title = "GetFirstAnimationOfType"
api_version = "101051"
category = "General"
+++

# GetFirstAnimationOfType

Retrieves the first animation of a specified type from a timeline.

## Signature

```lua
GetFirstAnimationOfType(animationType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationType | AnimationType | The type of animation to find. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The first animation of the specified type, or nil if not found. |

## Example

```lua
local animation = timeline:GetFirstAnimationOfType(animationType)
