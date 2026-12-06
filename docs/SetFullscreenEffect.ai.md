+++
title = "SetFullscreenEffect"
api_version = "101051"
category = "General"
+++

# SetFullscreenEffect

Sets a fullscreen visual effect with the specified type, parameters, and immediate update flag.

## Signature

```lua
SetFullscreenEffect(*[FullscreenEffectType|#FullscreenEffectType]* _effectType_, *number* _param1_, *number* _param2_, *bool* _immediateUpdate_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectType | [FullscreenEffectType|#FullscreenEffectType] | The type of fullscreen effect to apply. |
| param1 | number | The first parameter for the effect. |
| param2 | number | The second parameter for the effect. |
| immediateUpdate | bool | Whether to apply the effect immediately. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetFullscreenEffect(FULLSCREEN_EFFECT_NONE, 0, 0, true)
