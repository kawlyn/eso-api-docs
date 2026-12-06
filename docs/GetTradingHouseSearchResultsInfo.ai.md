+++
title = "GetTradingHouseSearchResultsInfo"
api_version = "101051"
category = "General"
+++

# GetTradingHouseSearchResultsInfo

Returns information about the current search results page, including the number of items, the current page number, and whether additional pages exist.

## Signature

```lua
GetTradingHouseSearchResultsInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItemsOnPage | integer | The number of items currently displayed on the search results page. |
| currentPage | integer | The number of the current search results page. |
| hasMorePages | bool | True if there are additional pages of results beyond the current one. |

## Example

```lua
local numItemsOnPage, currentPage, hasMorePages = GetTradingHouseSearchResultsInfo()
if numItemsOnPage == 0 then
    print("No results found on this page.")
else
    print("Page " .. currentPage .. " has " .. numItemsOnPage .. " items.")
    if hasMorePages then
        print("There are more pages available.")
    end
end
