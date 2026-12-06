+++
title = "GetItemCondition"
api_version = "101051"
category = "General"
+++

# GetItemCondition

Returns the current condition percentage of an item in the specified bag and slot.

## Signature

```lua
GetItemCondition([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| condition | integer | The current condition percentage of the item. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
local condition = GetItemCondition(bagId, slotIndex)
if condition == 100 then
    print("Item is fully repaired")
end
