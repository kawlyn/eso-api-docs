+++
title = "HousingEditorCanFurnitureBePathed"
api_version = "101051"
category = "General"
+++

# HousingEditorCanFurnitureBePathed

Checks whether a specific piece of furniture can be placed on a path in the housing editor.

## Signature

```lua
HousingEditorCanFurnitureBePathed(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBePathed | bool | True if the furniture can be placed on a path, false otherwise. |

## Example

```lua
local furnitureId = HousingEditorGetTargetInfo()
if not IsId64EqualToNumber(furnitureId, 0) then
    return HousingEditorCanFurnitureBePathed(furnitureId)
end
