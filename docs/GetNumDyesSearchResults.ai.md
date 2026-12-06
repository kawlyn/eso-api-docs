+++
title = "GetNumDyesSearchResults"
api_version = "101051"
category = "General"
+++

# GetNumDyesSearchResults

Returns the number of results found in the dye search.

## Signature

```lua
GetNumDyesSearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchResults | integer | The number of results found in the dye search. |

## Example

```lua
local count = GetNumDyesSearchResults()
for i = 1, count do
    local result = GetDyesSearchResult(i)
end
