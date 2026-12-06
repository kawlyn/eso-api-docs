+++
title = "GetNumHeraldryCrestCategories"
api_version = "101051"
category = "General"
+++

# GetNumHeraldryCrestCategories

Returns the number of available heraldry crest categories.

## Signature

```lua
GetNumHeraldryCrestCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCategories | integer | The number of heraldry crest categories. |

## Example

```lua
for i = 1, GetNumHeraldryCrestCategories() do
    local catName, icon = GetHeraldryCrestCategoryInfo(i)
end
