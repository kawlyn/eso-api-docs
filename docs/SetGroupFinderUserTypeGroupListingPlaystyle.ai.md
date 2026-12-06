+++
title = "SetGroupFinderUserTypeGroupListingPlaystyle"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingPlaystyle

Sets the playstyle for a specific user type in the group finder listing.

## Signature

```lua
SetGroupFinderUserTypeGroupListingPlaystyle([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, [GroupFinderPlaystyle|#GroupFinderPlaystyle] playstyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| playstyle | [GroupFinderPlaystyle|#GroupFinderPlaystyle] | The playstyle to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingPlaystyle(userType, playstyle)
