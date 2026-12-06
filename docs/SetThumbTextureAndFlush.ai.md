+++
title = "SetThumbTextureAndFlush"
api_version = "101051"
category = "General"
+++

# SetThumbTextureAndFlush

Sets the texture for a thumb element and optionally flushes the texture cache.

## Signature

```lua
SetThumbTextureAndFlush(string filename, string disabledFilename, string highlightedFilename, layout_measurement thumbWidth, layout_measurement thumbHeight, number texTop, number texLeft, number texBottom, number texRight, bool flush)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filename | string | The filename of the texture to use. |
| disabledFilename | string | The filename of the texture to use when disabled. |
| highlightedFilename | string | The filename of the texture to use when highlighted. |
| thumbWidth | layout_measurement | The width of the thumb. |
| thumbHeight | layout_measurement | The height of the thumb. |
| texTop | number | The top coordinate of the texture. |
| texLeft | number | The left coordinate of the texture. |
| texBottom | number | The bottom coordinate of the texture. |
| texRight | number | The right coordinate of the texture. |
| flush | bool | Whether to flush the texture cache. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
