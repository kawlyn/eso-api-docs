+++
title = "ChromaApplyCustomEffectFullColor"
api_version = "101051"
category = "General"
+++

# ChromaApplyCustomEffectFullColor

Applies a custom chroma effect to a specific device type using full color values and a specified blend mode.

## Signature

```lua
ChromaApplyCustomEffectFullColor([ChromaDeviceType|#ChromaDeviceType] deviceType, number red, number green, number blue, number alpha, [ChromaBlendMode|#ChromaBlendMode] blendMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The target device type for the effect. |
| red | number | The red color component value. |
| green | number | The green color component value. |
| blue | number | The blue color component value. |
| alpha | number | The alpha transparency value. |
| blendMode | [ChromaBlendMode|#ChromaBlendMode] | The blending mode to apply to the effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local deviceType = CHROMA_DEVICE_TYPE_UI
local red, green, blue, alpha = 1.0, 0.0, 0.0, 1.0
local blendMode = CHROMA_BLEND_MODE_ADD

ChromaApplyCustomEffectFullColor(deviceType, red, green, blue, alpha, blendMode)
