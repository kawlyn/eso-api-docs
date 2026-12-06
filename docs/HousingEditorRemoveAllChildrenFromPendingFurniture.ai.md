+++
title = "HousingEditorRemoveAllChildrenFromPendingFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorRemoveAllChildrenFromPendingFurniture

Removes all children from pending furniture in the housing editor.

## Signature

```lua
* HousingEditorRemoveAllChildrenFromPendingFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the request to remove all children from pending furniture. |

## Example

```lua
local function OnButtonClicked()
    HousingEditorRemoveAllChildrenFromPendingFurniture()
end
