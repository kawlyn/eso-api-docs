+++
title = "HasGroupListingForUserType"
api_version = "101051"
category = "Group & Instance"
+++

# HasGroupListingForUserType

Checks if the player has a group listing of the specified user type.

## Signature

```lua
HasGroupListingForUserType(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | Determines the type of group listing to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasGroupListingCreated | bool | Returns `true` if a listing of the specified type exists, otherwise `false`. |

## Example

```lua
if HasGroupListingForUserType(GROUP_FINDER_GROUP_LISTING_USER_TYPE_CREATED_GROUP_LISTING) then
    return GetManageListingCategoryListData()
else
    return GetCategoryListData()
end
