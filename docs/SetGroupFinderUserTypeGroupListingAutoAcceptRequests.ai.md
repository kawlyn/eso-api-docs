+++
title = "SetGroupFinderUserTypeGroupListingAutoAcceptRequests"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingAutoAcceptRequests

Sets whether a specific group finder listing type automatically accepts requests.

## Signature

```lua
SetGroupFinderUserTypeGroupListingAutoAcceptRequests([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, bool autoAcceptRequests)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of group finder listing. |
| autoAcceptRequests | bool | Whether to automatically accept requests. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingAutoAcceptRequests(GROUP_FINDER_USER_TYPE_DPS, true)
