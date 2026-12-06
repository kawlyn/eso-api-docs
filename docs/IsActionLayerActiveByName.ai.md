+++
title = "IsActionLayerActiveByName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsActionLayerActiveByName

Checks if an action layer is currently active based on its name.

## Signature

```lua
IsActionLayerActiveByName(*string* _layerName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The name of the action layer to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| active | bool | True if the layer is active, false otherwise. |

## Example

```lua
local actionLayerName = "UserInterfaceShortcuts"
if IsActionLayerActiveByName(actionLayerName) then
    RemoveActionLayerByName(actionLayerName)
end
