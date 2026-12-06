+++
title = "GetNumHelpCategories"
api_version = "101051"
category = "General"
+++

# GetNumHelpCategories

Returns the total number of help categories available in the game.

## Signature

```lua
GetNumHelpCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHelpCategories | integer | The total number of help categories available in the game. |

## Example

```lua
for categoryIndex = 1, GetNumHelpCategories() do
    local categoryName = GetHelpCategoryInfo(categoryIndex)
end
