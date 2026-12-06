+++
title = "GetItemInstanceId"
api_version = "101051"
category = "Group & Instance"
+++

# GetItemInstanceId

Retrieves the unique instance ID of an item located in a specific bag and slot.

## Signature

```lua
GetItemInstanceId(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | integer:nilable | The unique instance ID of the item, or nil if the slot is empty. |

## Example

```lua
local itemId = GetItemInstanceId(bagId, slotId)
