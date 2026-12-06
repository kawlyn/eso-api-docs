+++
title = "GetDyesSearchResult"
api_version = "101051"
category = "General"
+++

# GetDyesSearchResult

Retrieves the dye index for a specific search result index.

## Signature

```lua
GetDyesSearchResult(*luaindex* _searchResultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchResultIndex | luaindex | The index of the dye search result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeIndex | luaindex | The dye index associated with the specified search result index. |

## Example

```lua
local dyeIndex = GetDyesSearchResult(1)
