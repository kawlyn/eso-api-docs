+++
title = "ItemSetCollectionHasNewPieces"
api_version = "101051"
category = "General"
+++

# ItemSetCollectionHasNewPieces

Checks if the specified item set has any new pieces unlocked.

## Signature

```lua
ItemSetCollectionHasNewPieces(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The unique ID of the item set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasNewPieces | bool | True if the item set has new pieces, false otherwise. |

## Example

```lua
local hasNewPieces = ItemSetCollectionHasNewPieces(itemSetId)
if hasNewPieces then
    print("Item set has new pieces.")
end
