+++
title = "ClearBindsForUnknownActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ClearBindsForUnknownActions

Clears key bindings for actions that are unknown or no longer exist.

## Signature

```lua
ClearBindsForUnknownActions()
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
-- Clear key bindings for unknown actions when accepting a dialog
local dialog = {
    text = SI_DIALOG_ACCEPT,
    callback = function(dialog)
        ClearBindsForUnknownActions()
        if ADD_ON_MANAGER then
            ADD_ON_MANAGER:RefreshSavedKeybindsLabel()
        end
        ADDON_MANAGER_GAMEPAD:RefreshFooter()
    end
}
