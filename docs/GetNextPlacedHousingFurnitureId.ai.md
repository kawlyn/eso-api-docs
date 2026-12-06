+++
title = "GetNextPlacedHousingFurnitureId"
api_version = "101051"
category = "General"
+++

# GetNextPlacedHousingFurnitureId

Returns the next placed furniture ID in the housing editor, or nil if no more items exist.

## Signature

```lua
GetNextPlacedHousingFurnitureId(*id64:nilable* _lastFurnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastFurnitureId | id64:nilable | The ID of the last furniture item to find the next one for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextFurnitureId | id64:nilable | The next placed furniture ID in the list, or nil if there are no more items. |

## Example

```lua
local function GetNextPlacedFurnitureIdIter(state, lastFurnitureId)
    return GetNextPlacedHousingFurnitureId(lastFurnitureId)
end
