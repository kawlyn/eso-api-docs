+++
title = "InsertNamedActionLayerAbove"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# InsertNamedActionLayerAbove

Inserts a named action layer above an existing layer in the UI.

## Signature

```lua
InsertNamedActionLayerAbove(string layerName, string existingLayerName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The name of the new action layer to insert. |
| existingLayerName | string | The name of the existing action layer to insert the new layer above. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
InsertNamedActionLayerAbove("Death", GetString(SI_KEYBINDINGS_LAYER_GENERAL))
