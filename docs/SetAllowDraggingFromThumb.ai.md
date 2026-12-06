+++
title = "SetAllowDraggingFromThumb"
api_version = "101051"
category = "General"
+++

# SetAllowDraggingFromThumb

Controls whether dragging is allowed from the thumb of a scrollbar control.

## Signature

```lua
SetAllowDraggingFromThumb(bool allow)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| allow | bool | Determines whether dragging is allowed from the thumb. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local scrollbar = GetControl("MyControl", "ScrollBar")
scrollbar:SetAllowDraggingFromThumb(false)
