+++
title = "GetScrollExtents"
api_version = "101051"
category = "General"
+++

# GetScrollExtents

Returns the horizontal and vertical extents of a scroll control.

## Signature

```lua
GetScrollExtents()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| horizontal | number | The horizontal extent of the scroll content. |
| vertical | number | The vertical extent of the scroll content. |

## Example

```lua
local _, currentHeight = scrollControl:GetScrollExtents()
if currentHeight > 0 then
    -- logic
end
