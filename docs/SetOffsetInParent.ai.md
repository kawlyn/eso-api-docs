+++
title = "SetOffsetInParent"
api_version = "101051"
category = "General"
+++

# SetOffsetInParent

Sets the offset of an animation timeline relative to its parent timeline.

## Signature

```lua
SetOffsetInParent(offset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offset | integer | The offset in milliseconds to apply to the animation timeline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local introAnimation = self.introTimeline:GetAnimation(1)
introAnimation:SetOffsetInParent(ZO_BACKGROUND_INTRO_ANIMATION_DELAY_SECONDS * 1000)
