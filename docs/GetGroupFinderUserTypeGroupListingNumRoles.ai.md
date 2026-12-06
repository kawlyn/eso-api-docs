+++
title = "GetGroupFinderUserTypeGroupListingNumRoles"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingNumRoles

Returns the number of roles for a specific group finder listing user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingNumRoles([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group finder listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRoles | integer | The number of roles. |

## Example

```lua
local numRoles = GetGroupFinderUserTypeGroupListingNumRoles(userType)
