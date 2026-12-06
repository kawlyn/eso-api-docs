+++
title = "HasItemInSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# HasItemInSlot

Checks whether an item exists in the specified slot of the specified bag.

## Signature

```lua
HasItemInSlot(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to check. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasItemInSlot | bool | `true` if an item is in the slot, otherwise `false`. |

## Example

```lua
local hasItem = HasItemInSlot(BAG_WORN, 1)
