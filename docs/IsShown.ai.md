+++
title = "IsShown"
api_version = "101051"
category = "General"
+++

# IsShown

Checks whether a UI element is currently visible.

## Signature

```lua
IsShown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isShown | bool | `true` if the element is visible, `false` otherwise. |

## Example

```lua
local isShowingDialog = ZO_DIALOG_SYNC_OBJECT:IsShown()
if isShowingDialog then
    -- Handle dialog visibility
end
