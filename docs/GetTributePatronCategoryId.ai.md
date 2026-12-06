+++
title = "GetTributePatronCategoryId"
api_version = "101051"
category = "General"
+++

# GetTributePatronCategoryId

Returns the category ID associated with the specified patron ID.

## Signature

```lua
GetTributePatronCategoryId(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The category ID for the patron. |

## Example

```lua
local tributePatronCategoryId = GetTributePatronCategoryId(patronId)
if tributePatronCategoryId ~= 0 then
    local tributePatronCategoryData = TRIBUTE_DATA_MANAGER:GetOrCreateTributePatronCategoryData(tributePatronCategoryId)
end
