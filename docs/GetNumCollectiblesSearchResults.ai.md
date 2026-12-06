+++
title = "GetNumCollectiblesSearchResults"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectiblesSearchResults

Returns the total number of collectibles found by the current search.

## Signature

```lua
GetNumCollectiblesSearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchResults | integer | The total number of collectibles found by the current search. |

## Example

```lua
for i = 1, GetNumCollectiblesSearchResults() do
    local categoryIndex, subcategoryIndex, collectibleIndex = GetCollectiblesSearchResult(i)
end
