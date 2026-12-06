+++
title = "HousingEditorIsPlacingNewNode"
api_version = "101051"
category = "General"
+++

# HousingEditorIsPlacingNewNode

Checks whether the player is currently placing a new node in the housing editor.

## Signature

```lua
HousingEditorIsPlacingNewNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| placingNewNode | bool | True if the player is placing a new node, false otherwise. |

## Example

```lua
if HousingEditorIsPlacingNewNode() then
    print("Finish placement")
else
    print("Remove node")
end
