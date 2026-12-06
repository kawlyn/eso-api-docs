+++
title = "GetNumHeraldryBackgroundCategories"
api_version = "101051"
category = "General"
+++

# GetNumHeraldryBackgroundCategories

Returns the number of heraldry background categories available.

## Signature

```lua
GetNumHeraldryBackgroundCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCategories | integer | The number of heraldry background categories. |

## Example

```lua
local numCategories = GetNumHeraldryBackgroundCategories()
for i = 1, numCategories do
    local catName, upIcon = GetHeraldryBackgroundCategoryInfo(i)
end
