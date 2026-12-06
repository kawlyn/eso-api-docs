+++
title = "ChromaGenerateCustomEffect"
api_version = "101051"
category = "General"
+++

# ChromaGenerateCustomEffect

Generates a custom effect ID for the specified chroma device, effect type, and grid style.

## Signature

```lua
ChromaGenerateCustomEffect(*[ChromaDeviceType|#ChromaDeviceType]* _deviceType_, *[ChromaCustomEffectType|#ChromaCustomEffectType]* _customEffectType_, *[ChromaCustomEffectGridStyle|#ChromaCustomEffectGridStyle]* _gridStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | None |
| customEffectType | [ChromaCustomEffectType|#ChromaCustomEffectType] | None |
| gridStyle | [ChromaCustomEffectGridStyle|#ChromaCustomEffectGridStyle] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | None |

## Example

```lua
local deviceType = CHROMA_DEVICE_TYPE_KEYBOARD
local customEffectType = CHROMA_CUSTOM_EFFECT_TYPE_STATIC
local gridStyle = CHROMA_CUSTOM_EFFECT_GRID_STYLE_SOLID
local effectId = ChromaGenerateCustomEffect(deviceType, customEffectType, gridStyle)
