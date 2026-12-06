+++
title = "DoesGroupFinderSearchListingRequireInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderSearchListingRequireInviteCode

Determines whether a specific group finder search listing requires an invite code.

## Signature

```lua
DoesGroupFinderSearchListingRequireInviteCode(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresInviteCode | bool | True if the listing requires an invite code, otherwise false. |

## Example

```lua
return DoesGroupFinderSearchListingRequireInviteCode(self:GetListingIndex())
