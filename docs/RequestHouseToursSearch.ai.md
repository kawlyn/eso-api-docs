+++
title = "RequestHouseToursSearch"
api_version = "101051"
category = "General"
+++

# RequestHouseToursSearch

Requests a search for house tours based on the specified listing type and returns a search ID.

## Signature

```lua
RequestHouseToursSearch(*[HouseTourListingType|#HouseTourListingType]* _listingType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing to search for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| searchId | integer:nilable | The ID of the search request, or nil if the request failed. |

## Example

```lua
local searchId = RequestHouseToursSearch(listingType)
if searchId ~= nil then
    print("Search started with ID: " .. searchId)
end
