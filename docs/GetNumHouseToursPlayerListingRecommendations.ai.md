+++
title = "GetNumHouseToursPlayerListingRecommendations"
api_version = "101051"
category = "General"
+++

# GetNumHouseToursPlayerListingRecommendations

Returns the number of recommendations for a specific house listing.

## Signature

```lua
GetNumHouseToursPlayerListingRecommendations(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to check for recommendations. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recommendationCount | integer | The number of recommendations for the specified house. |

## Example

```lua
local houseId = 12345
local recommendCount = GetNumHouseToursPlayerListingRecommendations(houseId)
