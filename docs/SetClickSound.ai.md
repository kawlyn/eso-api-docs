+++
title = "SetClickSound"
api_version = "101051"
category = "General"
+++

# SetClickSound

Sets the sound played when a control is clicked.

## Signature

```lua
SetClickSound(*string* _clickSound_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| clickSound | string | The sound identifier to play when the control is clicked. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.closeButton:SetClickSound(SOUNDS.DIALOG_ACCEPT)
