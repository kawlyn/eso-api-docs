+++
title = "SetUpdateFunction"
api_version = "101051"
category = "General"
+++

# SetUpdateFunction

Sets a function to be called during the update phase of the animation.

## Signature

```lua
SetUpdateFunction(function functionRef)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| functionRef | function | The function to call during the update phase of the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = ANIMATION_MANAGER:CreateAnimation()
animation:SetUpdateFunction(function(animation, progress)
    print("Animation progress: " .. progress)
end)
