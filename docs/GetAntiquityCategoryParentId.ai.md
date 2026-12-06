+++
title = "GetAntiquityCategoryParentId"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryParentId

Returns the ID of the parent category for a given antiquity category.

## Signature

```lua
GetAntiquityCategoryParentId(*integer* _antiquityCategoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityCategoryId | integer | The ID of the antiquity category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setId | integer | The ID of the parent antiquity category, or 0 if the category has no parent. |

## Example

```lua
local parentCategoryId = GetAntiquityCategoryParentId(antiquityCategoryId)
if parentCategoryId ~= 0 then
    local parentCategoryData = ANTIQUITY_DATA_MANAGER:GetOrCreateAntiquityCategoryData(parentCategoryId)
    parentCategoryData:AddSubcategoryData(self)
end
