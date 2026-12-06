+++
title = "SetEditEnabled"
api_version = "101051"
category = "General"
+++

# SetEditEnabled

Enables or disables user input for an edit box control.

## Signature

```lua
SetEditEnabled(bool enabled)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Whether the edit box allows user input. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local editBox = dialog.billingInfoContainer.editBox
editBox:SetEditEnabled(false)
