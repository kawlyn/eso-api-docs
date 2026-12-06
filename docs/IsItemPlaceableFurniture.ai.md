+++
title = "IsItemPlaceableFurniture"
api_version = "101051"
category = "General"
+++

# IsItemPlaceableFurniture

Checks whether the specified item is a furnishing that can be placed in a house.

## Signature

```lua
IsItemPlaceableFurniture(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaceable | bool | True if the item is placeable furniture, false otherwise. |

## Example

```lua
local isPlaceable = IsItemPlaceableFurniture(bagId, slotIndex)
if isPlaceable then
    -- Logic to handle placeable furniture
end
