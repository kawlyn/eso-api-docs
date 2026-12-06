+++
title = "ChromaSetCustomSingleColorFadingEffectUsesAlphaChannel"
api_version = "101051"
category = "General"
+++

# ChromaSetCustomSingleColorFadingEffectUsesAlphaChannel

Sets whether a custom single color fading effect uses the alpha channel.

## Signature

```lua
ChromaSetCustomSingleColorFadingEffectUsesAlphaChannel(integer effectId, bool useAlphaChannel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the effect to configure. |
| useAlphaChannel | bool | Whether the effect should use the alpha channel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local effectId = 123
local useAlpha = true
ChromaSetCustomSingleColorFadingEffectUsesAlphaChannel(effectId, useAlpha)
