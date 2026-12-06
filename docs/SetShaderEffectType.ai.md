+++
title = "SetShaderEffectType"
api_version = "101051"
category = "General"
+++

# SetShaderEffectType

Sets the type of shader effect applied to a control.

## Signature

```lua
SetShaderEffectType(*[ShaderEffectType|#ShaderEffectType]* _shaderEffectType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| shaderEffectType | ShaderEffectType | The type of shader effect to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetShaderEffectType(SHADER_EFFECT_TYPE_WAVE)
