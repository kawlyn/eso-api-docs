+++
title = "IsItemSetCollectionPieceUnlocked"
api_version = "101051"
category = "General"
+++

# IsItemSetCollectionPieceUnlocked

Checks whether a specific item set collection piece is unlocked.

## Signature

```lua
IsItemSetCollectionPieceUnlocked(*integer* _pieceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pieceId | integer | The ID of the item set collection piece to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the piece is unlocked in the collection, false otherwise. |

## Example

```lua
local itemId = 12345
if IsItemSetCollectionPieceUnlocked(itemId) then
    print("The item is unlocked.")
else
    print("The item is locked.")
end
