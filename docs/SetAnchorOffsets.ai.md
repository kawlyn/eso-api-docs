+++
title = "SetAnchorOffsets"
api_version = "101051"
category = "General"
+++

# SetAnchorOffsets

Sets the horizontal and vertical offsets for a control's anchor at a specific index.

## Signature

```lua
SetAnchorOffsets(layout_measurement offsetX, layout_measurement offsetY, luaindex anchorIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetX | layout_measurement | None |
| offsetY | layout_measurement | None |
| anchorIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.scoreLabel:SetAnchorOffsets(5, style.scoreOffsetY)
