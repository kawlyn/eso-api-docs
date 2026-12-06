+++
title = "HousingEditorHasSelectablePathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorHasSelectablePathNode

Checks if a selectable path node exists in the housing editor.

## Signature

```lua
HousingEditorHasSelectablePathNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasTarget | bool | True if a selectable path node exists, otherwise false. |

## Example

```lua
if HousingEditorHasSelectablePathNode() then
    -- Logic to select a path node
end
