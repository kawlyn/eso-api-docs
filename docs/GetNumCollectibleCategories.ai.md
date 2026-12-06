+++
title = "GetNumCollectibleCategories"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectibleCategories

Returns the total number of collectible categories available in the game.

## Signature

```lua
GetNumCollectibleCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCategories | integer | The total number of collectible categories available in the game. |

## Example

```lua
for categoryIndex = 1, GetNumCollectibleCategories() do
    -- Logic to process each category
end
