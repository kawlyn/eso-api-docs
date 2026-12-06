+++
title = "GetCollectiblesSearchResult"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblesSearchResult

Retrieves the category, subcategory, and collectible index for a specific collectibles search result.

## Signature

```lua
GetCollectiblesSearchResult(*luaindex* _searchResultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchResultIndex | luaindex | The index of the collectibles search result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the collectible category. |
| subcategoryIndex | luaindex:nilable | The index of the collectible subcategory, or nil if none exists. |
| collectibleIndex | luaindex | The index of the collectible. |

## Example

```lua
local categoryIndex, subcategoryIndex, collectibleIndex = GetCollectiblesSearchResult(i)
