+++
title = "SetOwner"
api_version = "101051"
category = "General"
+++

# SetOwner

Sets the owner of a tooltip or autocomplete control and anchors it relative to the specified position on the owner.

## Signature

```lua
SetOwner(object owner, AnchorPosition position, number offsetX, number offsetY, AnchorPosition relativePoint)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| owner | object | The control to anchor the tooltip or autocomplete to. |
| position | AnchorPosition | The anchor position on the owner control. |
| offsetX | number | The horizontal offset from the anchor position. |
| offsetY | number | The vertical offset from the anchor position. |
| relativePoint | AnchorPosition | The anchor position on the tooltip or autocomplete control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_Tooltip:SetOwner(owner, TOPLEFT, 0, 0, TOPRIGHT)
