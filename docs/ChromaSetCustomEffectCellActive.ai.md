+++
title = "ChromaSetCustomEffectCellActive"
api_version = "101051"
category = "General"
+++

# ChromaSetCustomEffectCellActive

Sets the active state of a specific cell in a custom effect grid.

## Signature

```lua
ChromaSetCustomEffectCellActive(*integer* _effectId_, *luaindex* _rowIndex_, *luaindex* _columnIndex_, *bool* _isActive_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the custom effect. |
| rowIndex | luaindex | The row index of the cell. |
| columnIndex | luaindex | The column index of the cell. |
| isActive | bool | Whether the cell is active. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChromaSetCustomEffectCellActive(1, 0, 0, true)
