+++
title = "GetChromaKeyboardCellByChromaKeyboardKey"
api_version = "101051"
category = "General"
+++

# GetChromaKeyboardCellByChromaKeyboardKey

Returns the row and column indices for a given ChromaKeyboardKey.

## Signature

```lua
GetChromaKeyboardCellByChromaKeyboardKey(*[ChromaKeyboardKey|#ChromaKeyboardKey]* _chromaKeyboardKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chromaKeyboardKey | [ChromaKeyboardKey|#ChromaKeyboardKey] | The ChromaKeyboardKey to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rowIndex | luaindex | The row index of the key. |
| columnIndex | luaindex | The column index of the key. |

## Example

```lua
local row, col = GetChromaKeyboardCellByChromaKeyboardKey(chromaKey)
