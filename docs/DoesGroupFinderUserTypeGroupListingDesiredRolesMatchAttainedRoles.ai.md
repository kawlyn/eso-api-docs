+++
title = "DoesGroupFinderUserTypeGroupListingDesiredRolesMatchAttainedRoles"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingDesiredRolesMatchAttainedRoles

Checks if the desired roles match the attained roles for a specific group listing user type.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingDesiredRolesMatchAttainedRoles(userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user for the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| desiredRolesMatchAttainedRoles | bool | True if the desired roles match the attained roles, false otherwise. |

## Example

```lua
local match = DoesGroupFinderUserTypeGroupListingDesiredRolesMatchAttainedRoles(self:GetInternalUserType())
