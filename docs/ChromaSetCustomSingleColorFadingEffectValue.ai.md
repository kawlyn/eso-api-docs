+++
title = "ChromaSetCustomSingleColorFadingEffectValue"
api_version = "101051"
category = "General"
+++

# ChromaSetCustomSingleColorFadingEffectValue

Sets the fading effect value for a custom single color effect.

## Signature

```lua
ChromaSetCustomSingleColorFadingEffectValue(integer effectId, number fadeValue)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the effect to modify. |
| fadeValue | number | The fading value to set for the effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local effectId = 1
local fadeValue = 0.5
ChromaSetCustomSingleColorFadingEffectValue(effectId, fadeValue)
