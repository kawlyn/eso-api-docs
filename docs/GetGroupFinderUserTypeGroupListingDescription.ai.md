+++
title = "GetGroupFinderUserTypeGroupListingDescription"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingDescription

Retrieves the description string for a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingDescription(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The group finder user type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the specified user type. |

## Example

```lua
local description = GetGroupFinderUserTypeGroupListingDescription(GROUP_FINDER_USER_TYPE_LEADER)
