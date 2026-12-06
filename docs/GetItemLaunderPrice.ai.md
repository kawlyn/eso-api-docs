+++
title = "GetItemLaunderPrice"
api_version = "101051"
category = "General"
+++

# GetItemLaunderPrice

Returns the cost required to launder an item in the specified bag and slot.

## Signature

```lua
GetItemLaunderPrice(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| launderCost | integer | The launder cost. |

## Example

```lua
local launderPrice = GetItemLaunderPrice(bagId, slotIndex)
