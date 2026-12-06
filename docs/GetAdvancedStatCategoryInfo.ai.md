+++
title = "GetAdvancedStatCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetAdvancedStatCategoryInfo

Retrieves the display name and the number of stats for a specific advanced stat category ID.

## Signature

```lua
GetAdvancedStatCategoryInfo(integer categoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the advanced stat category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the category. |
| numStats | integer | The number of stats in the category. |

## Example

```lua
local numCategories = GetNumAdvancedStatCategories()
for categoryIndex = 1, numCategories do
    local categoryId = GetAdvancedStatsCategoryId(categoryIndex)
    local displayName, numStats = GetAdvancedStatCategoryInfo(categoryId)

    if numStats > 0 then
        -- Process category data
    end
end
