+++
title = "GetItemId"
api_version = "101051"
category = "General"
+++

# GetItemId

Retrieves the unique identifier of the item located in the specified container slot.

## Signature

```lua
GetItemId(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag|#Bag | The container identifier. |
| slotIndex | integer | The specific slot within the container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The unique identifier of the item. |

## Example

```lua
local itemId = GetItemId(bag, slot)
