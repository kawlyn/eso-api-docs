+++
title = "GetNumItemSetCollectionPieces"
api_version = "101051"
category = "General"
+++

# GetNumItemSetCollectionPieces

Returns the number of pieces for a specific item set collection.

## Signature

```lua
GetNumItemSetCollectionPieces(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPieces | integer | The number of pieces for the item set. |

## Example

```lua
for i = 1, GetNumItemSetCollectionPieces(itemSetId) do
    local pieceId, slot = GetItemSetCollectionPieceInfo(itemSetId, i)
end
