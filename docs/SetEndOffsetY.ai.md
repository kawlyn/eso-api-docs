+++
title = "SetEndOffsetY"
api_version = "101051"
category = "General"
+++

# SetEndOffsetY

Sets the ending Y offset for a translation animation.

## Signature

```lua
SetEndOffsetY(layout_measurement endY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endY | layout_measurement | The ending Y offset value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = ANIMATION_MANAGER:CreateTimeline()
animation:SetEndOffsetY(0)
