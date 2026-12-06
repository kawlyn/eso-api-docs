+++
title = "GetNumRecipeLists"
api_version = "101051"
category = "General"
+++

# GetNumRecipeLists

Returns the number of recipe lists available for the current crafting station.

## Signature

```lua
GetNumRecipeLists()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRecipeLists | integer | The number of recipe lists. |

## Example

```lua
for recipeListIndex = 1, GetNumRecipeLists() do
    -- Logic to process recipe lists
end
