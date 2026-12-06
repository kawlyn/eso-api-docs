+++
title = "DoesGroupFinderUserTypeGroupListingAutoAcceptRequests"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingAutoAcceptRequests

Checks whether auto-accept requests are enabled for a specific group finder user type.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingAutoAcceptRequests([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| autoAcceptRequests | bool | True if auto-accept requests are enabled, false otherwise. |

## Example

```lua
local autoAccept = DoesGroupFinderUserTypeGroupListingAutoAcceptRequests(GroupFinderGroupListingUserType.Leader)
