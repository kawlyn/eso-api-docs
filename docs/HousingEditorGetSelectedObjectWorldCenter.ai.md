+++
title = "HousingEditorGetSelectedObjectWorldCenter"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedObjectWorldCenter

Returns the world coordinates of the center of the currently selected housing object.

## Signature

```lua
HousingEditorGetSelectedObjectWorldCenter()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| centerX | number | The X coordinate of the center. |
| centerY | number | The Y coordinate of the center. |
| centerZ | number | The Z coordinate of the center. |

## Example

```lua
local centerX, centerY, centerZ = HousingEditorGetSelectedObjectWorldCenter()
