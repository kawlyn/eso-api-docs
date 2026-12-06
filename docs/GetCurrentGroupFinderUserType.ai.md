+++
title = "GetCurrentGroupFinderUserType"
api_version = "101051"
category = "Group & Instance"
+++

# GetCurrentGroupFinderUserType

Returns the current type of user in the group finder.

## Signature

```lua
GetCurrentGroupFinderUserType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The current type of user in the group finder. |

## Example

```lua
local currentUserType = GetCurrentGroupFinderUserType()
