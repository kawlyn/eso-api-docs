+++
title = "ChromaResetCustomEffectObject"
api_version = "101051"
category = "General"
+++

# ChromaResetCustomEffectObject

Resets the custom effect object for a specified device type.

## Signature

```lua
ChromaResetCustomEffectObject([ChromaDeviceType|#ChromaDeviceType] deviceType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The type of device to reset the custom effect object for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChromaResetCustomEffectObject(CHROMA_DEVICE_TYPE_KEYBOARD)
