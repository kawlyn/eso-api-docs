+++
title = "GetConsolidatedSmithingItemSetSearchResult"
api_version = "101051"
category = "General"
+++

# GetConsolidatedSmithingItemSetSearchResult

Retrieves the ID of a smithing item set from the search results at a specific index.

## Signature

```lua
GetConsolidatedSmithingItemSetSearchResult(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the item set in the search results. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the smithing item set. |

## Example

```lua
for i = 1, GetNumConsolidatedSmithingItemSetSearchResults() do
    local itemSetId = GetConsolidatedSmithingItemSetSearchResult(i)
    -- Use itemSetId here
end
