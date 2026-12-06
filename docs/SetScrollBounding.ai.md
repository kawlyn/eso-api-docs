+++
title = "SetScrollBounding"
api_version = "101051"
category = "General"
+++

# SetScrollBounding

Sets the scroll bounding mode for a scroll control.

## Signature

```lua
SetScrollBounding(bounding)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bounding | ScrollBounding | The scroll bounding mode to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local scrollControl = GetControl("MyControl", "MyScroll")
scrollControl:SetScrollBounding(SCROLL_BOUNDING_UNBOUND)
