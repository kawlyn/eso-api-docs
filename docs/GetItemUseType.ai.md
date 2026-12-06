+++
title = "GetItemUseType"
api_version = "101051"
category = "General"
+++

# GetItemUseType

Returns the use type of an item located in a specific bag and slot.

## Signature

```lua
GetItemUseType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemUseType | [ItemUseType|#ItemUseType] | The use type of the item. |

## Example

```lua
local bag = BAG_BACKPACK
local slot = 1
local onUseType = GetItemUseType(bag, slot)
if onUseType == ITEM_USE_TYPE_COMBINATION then
    -- Handle combination item logic
end
