+++
title = "HousingEditorGetSelectedFurnitureId"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedFurnitureId

Gets the ID of the furniture currently selected in the housing editor.

## Signature

```lua
HousingEditorGetSelectedFurnitureId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64:nilable | The ID of the furniture currently selected in the housing editor. |

## Example

```lua
local selectedFurnitureId = HousingEditorGetSelectedFurnitureId()
