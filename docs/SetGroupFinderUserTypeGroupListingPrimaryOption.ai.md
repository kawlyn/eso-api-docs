+++
title = "SetGroupFinderUserTypeGroupListingPrimaryOption"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingPrimaryOption

Sets the primary option for a group listing based on the specified user type and index.

## Signature

```lua
SetGroupFinderUserTypeGroupListingPrimaryOption(userType, index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| index | luaindex | The index of the primary option to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_LFG
local index = 1
SetGroupFinderUserTypeGroupListingPrimaryOption(userType, index)
