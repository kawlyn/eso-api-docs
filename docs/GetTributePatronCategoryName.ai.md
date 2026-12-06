+++
title = "GetTributePatronCategoryName"
api_version = "101051"
category = "General"
+++

# GetTributePatronCategoryName

Returns the localized name of a Tribute Patron category based on the provided category ID.

## Signature

```lua
GetTributePatronCategoryName(integer categoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the Tribute Patron category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | The localized name of the Tribute Patron category. |

## Example

```lua
local categoryName = GetTributePatronCategoryName(1)
