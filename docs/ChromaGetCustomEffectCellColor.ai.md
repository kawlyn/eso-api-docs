+++
title = "ChromaGetCustomEffectCellColor"
api_version = "101051"
category = "General"
+++

# ChromaGetCustomEffectCellColor

Returns the red, green, and blue color values for a specific cell in a custom effect table for a given device type.

## Signature

```lua
ChromaGetCustomEffectCellColor(*[ChromaDeviceType|#ChromaDeviceType]* _deviceType_, *luaindex* _rowIndex_, *luaindex* _columnIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deviceType | [ChromaDeviceType|#ChromaDeviceType] | Specifies the device type. |
| rowIndex | luaindex | Specifies the row index. |
| columnIndex | luaindex | Specifies the column index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red color component. |
| green | number | The green color component. |
| blue | number | The blue color component. |

## Example

No examples found in call sites.
