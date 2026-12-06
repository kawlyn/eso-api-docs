+++
title = "GetGroupFinderUserTypeGroupListingLeaderDisplayName"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingLeaderDisplayName

Returns the display name of the leader for a specific group finder listing user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingLeaderDisplayName([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | None |

## Example

```lua
local leaderName = GetGroupFinderUserTypeGroupListingLeaderDisplayName(userType)
