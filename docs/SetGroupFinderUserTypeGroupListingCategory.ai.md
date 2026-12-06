+++
title = "SetGroupFinderUserTypeGroupListingCategory"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingCategory

Sets the category for a specific group finder listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingCategory([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, [GroupFinderCategory|#GroupFinderCategory] category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| category | [GroupFinderCategory|#GroupFinderCategory] | The category to assign to the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingCategory(self:GetInternalUserType(), category)
