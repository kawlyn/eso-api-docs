+++
title = "GetLoreCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetLoreCategoryInfo

Retrieves the name, number of collections, and category ID for a specific lore category index.

## Signature

```lua
GetLoreCategoryInfo(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the lore category to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the lore category. |
| numCollections | integer | The number of collections within the category. |
| categoryId | integer | The internal ID of the lore category. |

## Example

```lua
for categoryIndex = 1, GetNumLoreCategories() do
    local categoryName, numCollections, categoryId = GetLoreCategoryInfo(categoryIndex)
end
