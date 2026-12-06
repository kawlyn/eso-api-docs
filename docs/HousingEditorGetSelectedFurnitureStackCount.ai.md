+++
title = "HousingEditorGetSelectedFurnitureStackCount"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedFurnitureStackCount

Returns the number of items in the currently selected furniture stack in the housing editor.

## Signature

```lua
HousingEditorGetSelectedFurnitureStackCount()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stackCount | integer | The number of items in the currently selected furniture stack. |

## Example

```lua
local stackCount = HousingEditorGetSelectedFurnitureStackCount()
if stackCount <= 1 then
    return GetString(SI_HOUSING_EDITOR_PLACE)
else
    return zo_strformat(SI_HOUSING_EDITOR_PLACE_WITH_STACK_COUNT, stackCount)
end
