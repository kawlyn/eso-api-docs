+++
title = "DoesGroupFinderFilterRequireInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderFilterRequireInviteCode

Returns a boolean indicating whether the Group Finder filter requires an invite code.

## Signature

```lua
DoesGroupFinderFilterRequireInviteCode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | Indicates whether the Group Finder filter requires an invite code. |

## Example

```lua
local requiresInviteCode = DoesGroupFinderFilterRequireInviteCode()
