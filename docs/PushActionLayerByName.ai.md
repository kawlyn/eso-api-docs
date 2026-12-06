+++
title = "PushActionLayerByName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PushActionLayerByName

Pushes an action layer onto the stack by its name to ensure it is active.

## Signature

```lua
PushActionLayerByName(*string* _layerName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The name of the action layer to push onto the stack. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PushActionLayerByName("OptionsWindow")
