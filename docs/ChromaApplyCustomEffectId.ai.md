+++
title = "ChromaApplyCustomEffectId"
api_version = "101051"
category = "General"
+++

# ChromaApplyCustomEffectId

Applies a custom chromatic effect using the specified effect ID.

## Signature

```lua
ChromaApplyCustomEffectId(*integer* _effectId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the custom effect to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChromaApplyCustomEffectId(effect:GetEffectId())
