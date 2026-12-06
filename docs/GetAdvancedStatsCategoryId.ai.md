+++
title = "GetAdvancedStatsCategoryId"
api_version = "101051"
category = "General"
+++

# GetAdvancedStatsCategoryId

Returns the ID of the advanced stat category at the specified index.

## Signature

```lua
GetAdvancedStatsCategoryId(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the advanced stat category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the advanced stat category. |

## Example

```lua
local numCategories = GetNumAdvancedStatCategories()
for categoryIndex = 1, numCategories do
    local categoryId = GetAdvancedStatsCategoryId(categoryIndex)
    local displayName, numStats = GetAdvancedStatCategoryInfo(categoryId)
end
