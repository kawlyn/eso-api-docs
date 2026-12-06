+++
title = "ChromaApplyCustomEffectCellColor"
api_version = "101051"
category = "General"
+++

# ChromaApplyCustomEffectCellColor

Applies a custom color to a specific cell within a chroma effect device.

## Signature

```lua
ChromaApplyCustomEffectCellColor(*[ChromaDeviceType|#ChromaDeviceType]* deviceType, *luaindex* rowIndex, *luaindex* columnIndex, *number* red, *number* green, *number* blue, *number* alpha, *[ChromaBlendMode|#ChromaBlendMode]* blendMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The target chroma device type. |
| rowIndex | luaindex | The row index of the cell. |
| columnIndex | luaindex | The column index of the cell. |
| red | number | The red color component (0.0 to 1.0). |
| green | number | The green color component (0.0 to 1.0). |
| blue | number | The blue color component (0.0 to 1.0). |
| alpha | number | The alpha transparency component (0.0 to 1.0). |
| blendMode | [ChromaBlendMode|#ChromaBlendMode] | The blending mode to use for the color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local deviceType = CHROMA_DEVICE_TYPE_CUSTOM
local blendMode = CHROMA_BLEND_MODE_ADD
local r, g, b, a = 1.0, 0.0, 0.0, 1.0
ChromaApplyCustomEffectCellColor(deviceType, 1, 1, r, g, b, a, blendMode)
