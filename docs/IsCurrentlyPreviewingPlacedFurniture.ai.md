+++
title = "IsCurrentlyPreviewingPlacedFurniture"
api_version = "101051"
category = "General"
+++

# IsCurrentlyPreviewingPlacedFurniture

Checks whether a specific placed furniture item is currently being previewed in the housing editor.

## Signature

```lua
IsCurrentlyPreviewingPlacedFurniture(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture item to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewing | bool | True if the furniture is currently being previewed, otherwise false. |

## Example

```lua
if IsCurrentlyPreviewingPlacedFurniture(furnitureId) then
    -- Handle preview state
end
