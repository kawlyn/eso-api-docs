+++
title = "SetGroupFinderFilterRequiresInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterRequiresInviteCode

Sets a boolean state indicating whether the group finder filter requires an invite code.

## Signature

```lua
SetGroupFinderFilterRequiresInviteCode(*bool* _setState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | A boolean value determining if the invite code requirement is enabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_CheckButton_SetToggleFunction(self.inviteCodeCheckbox, function(button, checked) SetGroupFinderFilterRequiresInviteCode(checked) end)
