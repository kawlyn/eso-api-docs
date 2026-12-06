+++
title = "ChromaSetCustomEffectSingleColorBlendMode"
api_version = "101051"
category = "General"
+++

# ChromaSetCustomEffectSingleColorBlendMode

Sets the blend mode for a single color custom effect in Chroma.

## Signature

```lua
ChromaSetCustomEffectSingleColorBlendMode(integer effectId, [ChromaBlendMode|#ChromaBlendMode] blendMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the custom effect. |
| blendMode | [ChromaBlendMode|#ChromaBlendMode] | The blend mode to apply to the custom effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local effectId = 1
local blendMode = ChromaBlendMode.ADDITIVE
ChromaSetCustomEffectSingleColorBlendMode(effectId, blendMode)
