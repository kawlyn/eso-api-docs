+++
title = "GetSmithingRefinedItemId"
api_version = "101051"
category = "General"
+++

# GetSmithingRefinedItemId

Retrieves the item ID of the refined item found at a specific slot in a bag.

## Signature

```lua
GetSmithingRefinedItemId(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to search. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| refinedItemId | integer:nilable | The item ID of the refined item, or nil if the slot does not contain a refined item. |

## Example

```lua
local refinedItemId = GetSmithingRefinedItemId(bagId, slotIndex)
if refinedItemId == self.questItemId then
    return true
end
