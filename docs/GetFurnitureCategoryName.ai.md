+++
title = "GetFurnitureCategoryName"
api_version = "101051"
category = "General"
+++

# GetFurnitureCategoryName

Returns the localized display name of a furniture category based on its ID.

## Signature

```lua
GetFurnitureCategoryName(integer furnitureCategoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCategoryId | integer | The ID of the furniture category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The localized name of the furniture category. |

## Example

```lua
local categoryId = 1
local categoryName = GetFurnitureCategoryName(categoryId)
d(categoryName)
