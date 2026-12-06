+++
title = "HousingEditorRequestRemovePathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestRemovePathNode

Requests the removal of a path node from the housing editor for a specific furniture item.

## Signature

```lua
HousingEditorRequestRemovePathNode(id64 furnitureId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

```lua
local result = HousingEditorRequestRemovePathNode(furnitureId, index)
