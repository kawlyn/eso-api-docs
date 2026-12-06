+++
title = "GetGroupFinderUserTypeGroupListingNumPrimaryOptions"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingNumPrimaryOptions

Returns the number of primary options for a specific group finder listing user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingNumPrimaryOptions([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group finder listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numOptions | integer | The number of primary options. |

## Example

```lua
local numOptions = GetGroupFinderUserTypeGroupListingNumPrimaryOptions(userType)
