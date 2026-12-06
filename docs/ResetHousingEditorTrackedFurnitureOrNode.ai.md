+++
title = "ResetHousingEditorTrackedFurnitureOrNode"
api_version = "101051"
category = "General"
+++

# ResetHousingEditorTrackedFurnitureOrNode

Resets the tracked furniture or node state in the housing editor.

## Signature

```lua
ResetHousingEditorTrackedFurnitureOrNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if not self.ourWaypointAdd then
    self.waypointToFurnitureId = nil
    self.waypointToPathIndex = nil
    ResetHousingEditorTrackedFurnitureOrNode()
end
