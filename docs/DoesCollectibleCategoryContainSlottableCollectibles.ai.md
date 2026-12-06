+++
title = "DoesCollectibleCategoryContainSlottableCollectibles"
api_version = "101051"
category = "Collectibles"
+++

# DoesCollectibleCategoryContainSlottableCollectibles

Checks if a collectible category contains items that can be slotted.

## Signature

```lua
DoesCollectibleCategoryContainSlottableCollectibles(luaindex topLevelIndex, luaindex:nilable categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The top-level index of the collectible category. |
| categoryIndex | luaindex:nilable | The specific category index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| containsSlottableCollectibles | bool | True if the category contains slottable collectibles, false otherwise. |

## Example

```lua
for categoryIndex, categoryData in ZO_COLLECTIBLE_DATA_MANAGER:CategoryIterator() do
    if DoesCollectibleCategoryContainSlottableCollectibles(categoryIndex) then
        -- Logic to add category to filter
    end
end
