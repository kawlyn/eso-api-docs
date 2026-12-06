+++
title = "IsActionLayerTopLayerByName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsActionLayerTopLayerByName

Checks whether the specified action layer is currently the topmost layer.

## Signature

```lua
IsActionLayerTopLayerByName(*string* _layerName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The name of the action layer to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTopLayer | bool | `true` if the layer is topmost, otherwise `false`. |

## Example

```lua
if IsActionLayerTopLayerByName("UIError") then
    print("UIError layer is on top.")
else
    print("UIError layer is not on top.")
end
