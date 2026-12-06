+++
title = "GetItemSetCollectionCategoryOrder"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryOrder

Returns the sort order for a specific item set collection category ID.

## Signature

```lua
GetItemSetCollectionCategoryOrder(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the item set collection category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| order | integer | The sort order of the category. |

## Example

```lua
local order = GetItemSetCollectionCategoryOrder(categoryId)
