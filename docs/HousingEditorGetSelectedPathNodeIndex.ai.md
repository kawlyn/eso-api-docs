+++
title = "HousingEditorGetSelectedPathNodeIndex"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedPathNodeIndex

Returns the index of the currently selected path node in the housing editor.

## Signature

```lua
HousingEditorGetSelectedPathNodeIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pathIndex | luaindex | The index of the currently selected path node in the housing editor. |

## Example

```lua
local selectedPathIndex = HousingEditorGetSelectedPathNodeIndex()
if selectedPathIndex == 5 then
    -- Logic for path node index 5
end
