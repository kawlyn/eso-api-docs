+++
title = "IsItemLockedSetPiece"
api_version = "101051"
category = "General"
+++

# IsItemLockedSetPiece

Checks whether the item in the specified slot is a locked set piece.

## Signature

```lua
IsItemLockedSetPiece(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLockedSetPiece | bool | True if the item is a locked set piece, otherwise false. |

## Example

```lua
local isLockedSetPiece = IsItemLockedSetPiece(bagId, slotIndex)
if isLockedSetPiece then
    -- Handle locked set piece logic
end
