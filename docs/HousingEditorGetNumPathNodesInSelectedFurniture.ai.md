+++
title = "HousingEditorGetNumPathNodesInSelectedFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorGetNumPathNodesInSelectedFurniture

Returns the number of path nodes currently selected in the furniture editor.

## Signature

```lua
HousingEditorGetNumPathNodesInSelectedFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPathNodes | integer | The number of path nodes currently selected in the furniture editor. |

## Example

```lua
local numLeft = HOUSING_MAX_FURNITURE_PATH_NODES - HousingEditorGetNumPathNodesInSelectedFurniture()
