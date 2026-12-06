+++
title = "DoesGroupFinderFilterRequireEnforceRoles"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderFilterRequireEnforceRoles

Checks whether the current group finder filter requires role enforcement and returns a boolean value indicating the requirement.

## Signature

```lua
DoesGroupFinderFilterRequireEnforceRoles()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | Indicates if role enforcement is required. |

## Example

```lua
if DoesGroupFinderFilterRequireEnforceRoles() then
    ZO_CheckButton_SetCheckState(self.ownRoleOnlyCheckbox, true)
end
