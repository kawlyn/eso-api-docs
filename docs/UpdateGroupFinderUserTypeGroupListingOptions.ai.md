+++
title = "UpdateGroupFinderUserTypeGroupListingOptions"
api_version = "101051"
category = "Group & Instance"
+++

# UpdateGroupFinderUserTypeGroupListingOptions

Updates the group listing options for a specific user type.

## Signature

```lua
UpdateGroupFinderUserTypeGroupListingOptions(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The user type to update options for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
UpdateGroupFinderUserTypeGroupListingOptions(self:GetInternalUserType())
