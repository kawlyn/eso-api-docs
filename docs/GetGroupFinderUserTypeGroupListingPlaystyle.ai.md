+++
title = "GetGroupFinderUserTypeGroupListingPlaystyle"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingPlaystyle

Retrieves the playstyle for a specific group finder user type listing.

## Signature

```lua
GetGroupFinderUserTypeGroupListingPlaystyle(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The user type for the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playstyle | GroupFinderPlaystyle | The playstyle of the group listing. |

## Example

```lua
local playstyle = GetGroupFinderUserTypeGroupListingPlaystyle(userType)
