+++
title = "ChromaApplyCustomEffectRowColor"
api_version = "101051"
category = "General"
+++

# ChromaApplyCustomEffectRowColor

Applies a custom color effect to a specific row of a chroma device.

## Signature

```lua
ChromaApplyCustomEffectRowColor(*[ChromaDeviceType|#ChromaDeviceType]* _deviceType_, *luaindex* _rowIndex_, *number* _red_, *number* _green_, *number* _blue_, *number* _alpha_, *[ChromaBlendMode|#ChromaBlendMode]* _blendMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The type of chroma device. |
| rowIndex | luaindex | The index of the row to apply the effect to. |
| red | number | The red color component. |
| green | number | The green color component. |
| blue | number | The blue color component. |
| alpha | number | The alpha transparency component. |
| blendMode | [ChromaBlendMode|#ChromaBlendMode] | The blending mode to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
