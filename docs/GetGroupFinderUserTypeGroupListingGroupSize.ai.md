+++
title = "GetGroupFinderUserTypeGroupListingGroupSize"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingGroupSize

Retrieves the group size for a specific user type in the group finder listing.

## Signature

```lua
GetGroupFinderUserTypeGroupListingGroupSize([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for which to get the group size. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSize | [GroupFinderGroupSize|#GroupFinderGroupSize] | The group size for the specified user type. |

## Example

```lua
local userType = GROUP_FINDER_GROUP_LISTING_USER_TYPE_DPS
local groupSize = GetGroupFinderUserTypeGroupListingGroupSize(userType)
