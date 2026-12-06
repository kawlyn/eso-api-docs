+++
title = "IsGUIResizing"
api_version = "101051"
category = "General"
+++

# IsGUIResizing

Returns true if the user is currently resizing a GUI element.

## Signature

```lua
IsGUIResizing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGUIResizing | bool | Returns true if the user is currently resizing a GUI element. |

## Example

```lua
if not IsGUIResizing() then
    PlaySound(SOUNDS.DIALOG_ACCEPT)
    self:Commit()
end
