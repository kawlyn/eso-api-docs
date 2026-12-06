+++
title = "GetItemFurnitureDataId"
api_version = "101051"
category = "General"
+++

# GetItemFurnitureDataId

Retrieves the furniture data ID for an item located in a specific bag and slot.

## Signature

```lua
GetItemFurnitureDataId(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The furniture data ID. |

## Example

```lua
local furnitureDataId = GetItemFurnitureDataId(itemData.bagId, itemData.slotIndex)
if furnitureDataId ~= 0 then
    local categoryId = GetFurnitureDataCategoryInfo(furnitureDataId)
end
