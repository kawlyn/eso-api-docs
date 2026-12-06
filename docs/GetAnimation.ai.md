+++
title = "GetAnimation"
api_version = "101051"
category = "General"
+++

# GetAnimation

Retrieves an animation object from a timeline based on the provided index.

## Signature

```lua
GetAnimation(luaindex animationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationIndex | luaindex | The index of the animation to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The animation object at the specified index. |

## Example

```lua
local animation = timeline:GetAnimation(1)
