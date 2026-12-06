+++
title = "CancelGroupFinderFilterOptionsChanges"
api_version = "101051"
category = "Group & Instance"
+++

# CancelGroupFinderFilterOptionsChanges

Cancels unsaved changes to the Group Finder filter options when the user dismisses the Additional Filters dialog.

## Signature

```lua
CancelGroupFinderFilterOptionsChanges()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local dialog = ZO_Dialogs.GetCurrentDialog()
CancelGroupFinderFilterOptionsChanges()
ZO_Dialogs_ReleaseDialogOnButtonPress("GROUP_FINDER_ADDITIONAL_FILTERS_GAMEPAD")
