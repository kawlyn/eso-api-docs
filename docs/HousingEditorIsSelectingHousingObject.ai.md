+++
title = "HousingEditorIsSelectingHousingObject"
api_version = "101051"
category = "General"
+++

# HousingEditorIsSelectingHousingObject

Returns true if an object is currently selected in the housing editor.

## Signature

```lua
HousingEditorIsSelectingHousingObject()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSelectingAnyObject | bool | True if an object is currently selected in the housing editor. |

## Example

```lua
local isSelectingAnyObject = HousingEditorIsSelectingHousingObject()
if isSelectingAnyObject then
    -- Logic to handle selected object
end
