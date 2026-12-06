+++
title = "GetItemSetCollectionCategoryName"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryName

Returns the localized name of an item set collection category based on the provided category ID.

## Signature

```lua
GetItemSetCollectionCategoryName(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the item set collection category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the item set collection category. |

## Example

```lua
local categoryName = GetItemSetCollectionCategoryName(categoryId)
