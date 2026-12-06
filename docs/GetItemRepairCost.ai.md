+++
title = "GetItemRepairCost"
api_version = "101051"
category = "General"
+++

# GetItemRepairCost

Returns the cost required to repair an item in a specific bag and slot.

## Signature

```lua
GetItemRepairCost(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| repairCost | integer | The cost required to repair the item. |

## Example

```lua
local repairCost = GetItemRepairCost(bagId, slotIndex)
if repairCost > 0 then
    -- Handle repair logic
end
