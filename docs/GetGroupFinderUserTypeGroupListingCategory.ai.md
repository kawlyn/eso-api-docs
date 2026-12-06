+++
title = "GetGroupFinderUserTypeGroupListingCategory"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingCategory

Returns the category associated with a specific group listing user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingCategory([GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType] | Identifies the group listing user type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GroupFinderCategory] | The category associated with the specified user type. |

## Example

```lua
local category = GetGroupFinderUserTypeGroupListingCategory(GROUP_FINDER_GROUP_LISTING_USER_TYPE_CREATED_GROUP_LISTING)
