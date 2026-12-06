+++
title = "GetActionIndicesFromName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionIndicesFromName

Retrieves the layer, category, and action indices for a specified action name.

## Signature

```lua
GetActionIndicesFromName(actionName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex:nilable | The layer index of the action. |
| categoryIndex | luaindex:nilable | The category index of the action. |
| actionIndex | luaindex:nilable | The action index of the action. |

## Example

```lua
local layerIndex, categoryIndex, actionIndex = GetActionIndicesFromName("MyAction")
