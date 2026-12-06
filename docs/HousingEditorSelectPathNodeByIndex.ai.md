+++
title = "HousingEditorSelectPathNodeByIndex"
api_version = "101051"
category = "General"
+++

# HousingEditorSelectPathNodeByIndex

Selects a specific path node for a piece of furniture in the housing editor based on its index.

## Signature

```lua
HousingEditorSelectPathNodeByIndex(*id64* _furnitureId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture item. |
| index | luaindex | The index of the path node to select. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

```lua
local result = HousingEditorSelectPathNodeByIndex(123456789, 0)
