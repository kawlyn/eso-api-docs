+++
title = "SetDuration"
api_version = "101051"
category = "General"
+++

# SetDuration

Sets the duration of an animation in milliseconds.

## Signature

```lua
SetDuration(*integer* _durationMs_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMs | integer | The duration of the animation in milliseconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = self.timeline:GetFirstAnimation()
local durationMS = 2000
animation:SetDuration(durationMS)
