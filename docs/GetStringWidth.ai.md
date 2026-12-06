+++
title = "GetStringWidth"
api_version = "101051"
category = "General"
+++

# GetStringWidth

Returns the width of the specified text string in pixels.

## Signature

```lua
function GetStringWidth(text)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text string to measure. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scaledWidthTextLayoutNative | number | The width of the text in pixels. |

## Example

```lua
local label = CONTROL:GetNamedChild("Label")
local textWidth = label:GetStringWidth("Sample Text")
