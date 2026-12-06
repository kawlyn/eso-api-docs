+++
title = "GetItemUniqueId"
api_version = "101051"
category = "General"
+++

# GetItemUniqueId

Returns the unique identifier for an item in a specific bag and slot.

## Signature

```lua
GetItemUniqueId(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | id64:nilable | The unique identifier of the item, or nil if the slot is empty. |

## Example

```lua
local uniqueId = SHARED_INVENTORY:GetItemUniqueId(BAG_BACKPACK, 1)
