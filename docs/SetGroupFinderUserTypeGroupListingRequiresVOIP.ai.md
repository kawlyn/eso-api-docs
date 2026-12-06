+++
title = "SetGroupFinderUserTypeGroupListingRequiresVOIP"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingRequiresVOIP

Sets whether a specific group finder user type listing requires voice communication.

## Signature

```lua
SetGroupFinderUserTypeGroupListingRequiresVOIP(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_, *bool* _setState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| setState | bool | The state of the VOIP requirement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_LEADER
SetGroupFinderUserTypeGroupListingRequiresVOIP(userType, true)
