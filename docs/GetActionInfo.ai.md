+++
title = "GetActionInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionInfo

Retrieves the name, rebindability, and hidden status of a specific action based on layer, category, and action indices.

## Signature

```lua
GetActionInfo(*luaindex* _layerIndex_, *luaindex* _categoryIndex_, *luaindex* _actionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | The layer index. |
| categoryIndex | luaindex | The category index. |
| actionIndex | luaindex | The action index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action. |
| isRebindable | bool | True if the action can be rebound. |
| isHidden | bool | True if the action is hidden. |

## Example

```lua
local actionName, isRebindable, isHidden = GetActionInfo(layerIndex, categoryIndex, actionIndex)
