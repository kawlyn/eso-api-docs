+++
title = "GetStringWidthScaled"
api_version = "101051"
category = "General"
+++

# GetStringWidthScaled

Calculates the width of a string rendered with a specific font, scale, and space type.

## Signature

```lua
*GetStringWidthScaled(*object* _fontObject_, *string* _text_, *number* _scale_, *[Space|#Space]* _space_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| fontObject | object | The font object to use for rendering the text. |
| text | string | The text string to measure. |
| scale | number | The scale factor to apply to the text. |
| space | [Space|#Space] | The space type to use (e.g., `SPACE_INTERFACE`). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringWidthScaled | number | The calculated width of the text. |

## Example

```lua
local width = GetStringWidthScaled(ZoFontGame, "Test Text", 1, SPACE_INTERFACE)
