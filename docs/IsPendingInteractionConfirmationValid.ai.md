+++
title = "IsPendingInteractionConfirmationValid"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsPendingInteractionConfirmationValid

Checks if a pending interaction confirmation is still valid.

## Signature

```lua
IsPendingInteractionConfirmationValid()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | Returns `true` if the pending interaction confirmation is valid, otherwise `false`. |

## Example

```lua
if not IsPendingInteractionConfirmationValid() then
    ZO_Dialogs_ReleaseDialog(dialog)
end
