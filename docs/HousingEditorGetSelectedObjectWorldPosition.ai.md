+++
title = "HousingEditorGetSelectedObjectWorldPosition"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedObjectWorldPosition

Retrieves the world position coordinates (X, Y, Z) of the currently selected object in the housing editor.

## Signature

```lua
HousingEditorGetSelectedObjectWorldPosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |

## Example

```lua
self.focusInitialX, self.focusInitialY, self.focusInitialZ = HousingEditorGetSelectedObjectWorldPosition()
