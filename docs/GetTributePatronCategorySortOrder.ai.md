+++
title = "GetTributePatronCategorySortOrder"
api_version = "101051"
category = "General"
+++

# GetTributePatronCategorySortOrder

Returns the sort order for a specific Tribute patron category.

## Signature

```lua
GetTributePatronCategorySortOrder(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the Tribute patron category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sortOrder | integer | The sort order of the category. |

## Example

```lua
local order = GetTributePatronCategorySortOrder(categoryId)
