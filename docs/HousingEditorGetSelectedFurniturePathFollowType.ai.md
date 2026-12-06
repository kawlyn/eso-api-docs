+++
title = "HousingEditorGetSelectedFurniturePathFollowType"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedFurniturePathFollowType

Retrieves the path follow type of the currently selected furniture item in the housing editor.

## Signature

```lua
HousingEditorGetSelectedFurniturePathFollowType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| followType | PathFollowType | The path follow type of the currently selected furniture item. |

## Example

```lua
local currentFollowType = HousingEditorGetSelectedFurniturePathFollowType()
print("Current follow type: " .. currentFollowType)
