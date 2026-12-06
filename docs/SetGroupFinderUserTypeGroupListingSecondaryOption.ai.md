+++
title = "SetGroupFinderUserTypeGroupListingSecondaryOption"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingSecondaryOption

Sets the secondary option for a group listing based on the specified user type and index.

## Signature

```lua
SetGroupFinderUserTypeGroupListingSecondaryOption([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user for the group listing. |
| index | luaindex | The index of the secondary option to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Example usage based on call site
local userType = GROUP_FINDER_USER_TYPE_DPS
local index = 1
SetGroupFinderUserTypeGroupListingSecondaryOption(userType, index)
