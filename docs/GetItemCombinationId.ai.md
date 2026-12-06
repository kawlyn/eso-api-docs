+++
title = "GetItemCombinationId"
api_version = "101051"
category = "General"
+++

# GetItemCombinationId

Retrieves the unique identifier for a combination item based on its bag and slot.

## Signature

```lua
GetItemCombinationId(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The combination ID for the item. |

## Example

```lua
local combinationId = GetItemCombinationId(bag, slot)
