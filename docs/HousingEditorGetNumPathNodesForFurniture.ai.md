+++
title = "HousingEditorGetNumPathNodesForFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorGetNumPathNodesForFurniture

Returns the number of path nodes assigned to a specific piece of furniture in the housing editor.

## Signature

```lua
HousingEditorGetNumPathNodesForFurniture(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture piece. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNodes | integer | The number of path nodes for the furniture. |

## Example

```lua
local numNodes = HousingEditorGetNumPathNodesForFurniture(furnitureId)
