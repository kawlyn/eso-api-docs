+++
title = "GetGroupFinderSearchNumListings"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchNumListings

Returns the number of listings found in the current group finder search.

## Signature

```lua
GetGroupFinderSearchNumListings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numListings | integer | The number of listings found in the current group finder search. |

## Example

```lua
local numListings = GetGroupFinderSearchNumListings()
for listingIndex = 1, numListings do
    print("Listing " .. listingIndex)
end
