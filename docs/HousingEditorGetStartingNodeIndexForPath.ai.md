+++
title = "HousingEditorGetStartingNodeIndexForPath"
api_version = "101051"
category = "General"
+++

# HousingEditorGetStartingNodeIndexForPath

Returns the index of the starting node for the specified furniture path.

## Signature

```lua
HousingEditorGetStartingNodeIndexForPath(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture path. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the starting node for the furniture path. |

## Example

```lua
local startingIndex = HousingEditorGetStartingNodeIndexForPath(furnitureId)
