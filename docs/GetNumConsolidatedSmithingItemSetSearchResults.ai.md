+++
title = "GetNumConsolidatedSmithingItemSetSearchResults"
api_version = "101051"
category = "General"
+++

# GetNumConsolidatedSmithingItemSetSearchResults

Returns the number of consolidated smithing item set search results.

## Signature

```lua
GetNumConsolidatedSmithingItemSetSearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchResults | integer | The number of consolidated smithing item set search results. |

## Example

```lua
local numResults = GetNumConsolidatedSmithingItemSetSearchResults()
for i = 1, numResults do
    local itemSetId = GetConsolidatedSmithingItemSetSearchResult(i)
end
