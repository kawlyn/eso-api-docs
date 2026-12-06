+++
title = "GetCurrentHouseTourListingTags"
api_version = "101051"
category = "General"
+++

# GetCurrentHouseTourListingTags

Gets the tags associated with the current house tour listing.

## Signature

```lua
GetCurrentHouseTourListingTags()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tag | table | A table of `HouseTourListingTag` values. |

## Example

```lua
local tags = {GetCurrentHouseTourListingTags()}
