+++
title = "HousingEditorBeginPlaceNewPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorBeginPlaceNewPathNode

Begins the process of placing a new path node in the housing editor at the specified index.

## Signature

```lua
HousingEditorBeginPlaceNewPathNode(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index for the new path node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request to begin placing the new path node. |

## Example

```lua
local insertIndex = 1
local result = HousingEditorBeginPlaceNewPathNode(insertIndex)
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
