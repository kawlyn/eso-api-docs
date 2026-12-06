+++
title = "AddItemToConsumeAttunableStationsMessage"
api_version = "101051"
category = "General"
+++

# AddItemToConsumeAttunableStationsMessage

Adds an item to the message for consuming attunable stations and returns whether the item was successfully added.

## Signature

```lua
AddItemToConsumeAttunableStationsMessage([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag containing the item. |
| slotIndex | integer | The slot index of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasItemAdded | bool | True if the item was added, false otherwise. |

## Example

```lua
local itemsToAdd = { { bag = BACKPACK_BAG, index = 1 }, { bag = BANK_BAG, index = 0 } }
local addedAllItems = true
for _, item in ipairs(itemsToAdd) do
    if not AddItemToConsumeAttunableStationsMessage(item.bag, item.index) then
        addedAllItems = false
        break
    end
end
