+++
title = "GetItemSetCollectionPieceInfo"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionPieceInfo

Retrieves the ID and slot of a specific piece within an item set collection.

## Signature

```lua
GetItemSetCollectionPieceInfo(*integer* _itemSetId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| index | luaindex | The index of the piece within the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pieceId | integer | The ID of the item set collection piece. |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | The slot of the item set collection piece. |

## Example

```lua
local pieceId, slot = GetItemSetCollectionPieceInfo(itemSetId, index)
