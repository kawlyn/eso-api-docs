+++
title = "GetHousingEditorMode"
api_version = "101051"
category = "General"
+++

# GetHousingEditorMode

Returns the current mode of the housing editor.

## Signature

```lua
GetHousingEditorMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mode | HousingEditorMode | The current mode of the housing editor. |

## Example

```lua
local currentMode = GetHousingEditorMode()
if currentMode == HOUSING_EDITOR_MODE_SELECTION then
    -- Logic for selection mode
end
