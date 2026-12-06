+++
title = "GetItemSetCollectionCategoryId"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryId

Returns the category ID for the collection associated with the specified item set.

## Signature

```lua
GetItemSetCollectionCategoryId(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The category ID of the item set's collection. Returns 0 if the item set is not part of a collection. |

## Example

```lua
local itemSetCollectionCategoryId = GetItemSetCollectionCategoryId(itemSetId)
if itemSetCollectionCategoryId ~= 0 then
    ITEM_SET_COLLECTIONS_DATA_MANAGER:GetOrCreateItemSetCollectionCategoryData(itemSetCollectionCategoryId)
end
