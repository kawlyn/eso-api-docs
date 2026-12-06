+++
title = "GetNumAchievementCategories"
api_version = "101051"
category = "General"
+++

# GetNumAchievementCategories

Returns the total number of achievement categories available in the game.

## Signature

```lua
GetNumAchievementCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCategories | integer | The total number of achievement categories. |

## Example

```lua
for i = 1, GetNumAchievementCategories() do
    -- Iterate through achievement categories
end
