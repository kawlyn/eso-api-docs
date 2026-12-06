+++
title = "GetNumLoreCategories"
api_version = "101051"
category = "General"
+++

# GetNumLoreCategories

Returns the total number of lore categories available in the game.

## Signature

```lua
GetNumLoreCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTopCategories | integer | The total number of lore categories. |

## Example

```lua
local numCategories = GetNumLoreCategories()
for i = 1, numCategories do
    local categoryName, numCollections = GetLoreCategoryInfo(i)
    -- Process category i
end
