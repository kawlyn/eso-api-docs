+++
title = "HousingEditorRequestSetStartingNodeIndex"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestSetStartingNodeIndex

Requests to set the starting node index for a furniture item in the housing editor.

## Signature

```lua
HousingEditorRequestSetStartingNodeIndex(*id64* _furnitureId_, *luaindex* _startingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| startingIndex | luaindex | The index of the starting node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

```lua
local result = HousingEditorRequestSetStartingNodeIndex(furnitureId, pathIndex)
