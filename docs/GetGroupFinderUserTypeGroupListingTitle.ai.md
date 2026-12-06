+++
title = "GetGroupFinderUserTypeGroupListingTitle"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingTitle

Retrieves the title string associated with a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingTitle([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The group finder user type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title string associated with the user type. |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_LEADER
local title = GetGroupFinderUserTypeGroupListingTitle(userType)
