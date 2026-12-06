+++
title = "IsGroupFinderSearchListingActiveApplication"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupFinderSearchListingActiveApplication

Checks if the user has applied to a specific group finder search listing.

## Signature

```lua
IsGroupFinderSearchListingActiveApplication(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAppliedTo | bool | True if the user has applied to the listing, false otherwise. |

## Example

```lua
local isActive = IsGroupFinderSearchListingActiveApplication(listingIndex)
