+++
title = "GetOverscanOffsets"
api_version = "101051"
category = "General"
+++

# GetOverscanOffsets

Retrieves the current horizontal, vertical, width, and height offsets of the screen's overscan area.

## Signature

```lua
GetOverscanOffsets()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetX | integer | The horizontal offset of the overscan area. |
| offsetY | integer | The vertical offset of the overscan area. |
| offsetWidth | integer | The width of the overscan area. |
| offsetHeight | integer | The height of the overscan area. |

## Example

```lua
local x, y, width, height = GetOverscanOffsets()

if x ~= 0 or y ~= 0 or width ~= 0 or height ~= 0 then
    -- Handle non-zero overscan
end
