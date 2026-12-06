+++
title = "HousingEditorIsPreviewInspectionEnabled"
api_version = "101051"
category = "General"
+++

# HousingEditorIsPreviewInspectionEnabled

Checks whether the housing preview inspection mode is currently enabled.

## Signature

```lua
HousingEditorIsPreviewInspectionEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | True if inspection mode is enabled, false otherwise. |

## Example

```lua
local isEnabled = HousingEditorIsPreviewInspectionEnabled()
ZO_CheckButton_SetCheckState(checkButton, isEnabled)
