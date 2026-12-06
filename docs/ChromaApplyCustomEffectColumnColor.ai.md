+++
title = "ChromaApplyCustomEffectColumnColor"
api_version = "101051"
category = "General"
+++

# ChromaApplyCustomEffectColumnColor

Applies a custom color effect to a specific column on a chroma device.

## Signature

```lua
ChromaApplyCustomEffectColumnColor(ChromaDeviceType deviceType, luaindex columnIndex, number red, number green, number blue, number alpha, ChromaBlendMode blendMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The target chroma device type. |
| columnIndex | luaindex | The index of the column to apply the effect to. |
| red | number | The red channel value (0-1). |
| green | number | The green channel value (0-1). |
| blue | number | The blue channel value (0-1). |
| alpha | number | The alpha channel value (0-1). |
| blendMode | [ChromaBlendMode|#ChromaBlendMode] | The blending mode to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
