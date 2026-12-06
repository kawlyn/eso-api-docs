+++
title = "GetGroupFinderUserTypeGroupListingOptionsSelectionText"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingOptionsSelectionText

Returns the primary and secondary option text strings for a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingOptionsSelectionText([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for which to retrieve the option selection text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryOptionText | string | The text for the primary option selection. |
| secondaryOptionText | string | The text for the secondary option selection. |

## Example

```lua
local primaryOptionText, secondaryOptionText = GetGroupFinderUserTypeGroupListingOptionsSelectionText(self:GetInternalUserType())
