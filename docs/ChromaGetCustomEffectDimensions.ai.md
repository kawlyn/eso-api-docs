+++
title = "ChromaGetCustomEffectDimensions"
api_version = "101051"
category = "General"
+++

# ChromaGetCustomEffectDimensions

Gets the number of rows and columns for a custom chroma effect based on the specified device type.

## Signature

```lua
ChromaGetCustomEffectDimensions([ChromaDeviceType|#ChromaDeviceType] deviceType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | The type of chroma device. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRows | integer | The number of rows. |
| numColumn | integer | The number of columns. |

## Example

```lua
local numRows, numColumn = ChromaGetCustomEffectDimensions(deviceType)
