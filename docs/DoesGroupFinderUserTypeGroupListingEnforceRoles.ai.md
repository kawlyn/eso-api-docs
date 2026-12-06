+++
title = "DoesGroupFinderUserTypeGroupListingEnforceRoles"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingEnforceRoles

Checks if the specified group listing user type enforces role restrictions.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingEnforceRoles([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of group listing user to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enforceRoles | bool | True if the group listing enforces roles, false otherwise. |

## Example

```lua
if DoesGroupFinderUserTypeGroupListingEnforceRoles(GROUP_FINDER_GROUP_LISTING_USER_TYPE_APPLIED_TO_GROUP_LISTING) then
    -- Show warning dialog
end
