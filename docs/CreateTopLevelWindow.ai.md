+++
title = "CreateTopLevelWindow"
api_version = "101051"
category = "General"
+++

# CreateTopLevelWindow

Creates a top-level window control with the specified name and returns it.

## Signature

```lua
CreateTopLevelWindow(string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the top-level window. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The created top-level window control. |

## Example

```lua
local indicatorName = "ZO_HousingEditorAxisIndicators"
local window = WINDOW_MANAGER:CreateTopLevelWindow(indicatorName)
window:SetAnchor(CENTER, GuiRoot, CENTER)
