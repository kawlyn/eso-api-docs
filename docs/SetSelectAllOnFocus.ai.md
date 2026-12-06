+++
title = "SetSelectAllOnFocus"
api_version = "101051"
category = "General"
+++

# SetSelectAllOnFocus

Enables the behavior where text is selected when the control gains focus.

## Signature

```lua
SetSelectAllOnFocus(bool enabled)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Determines if the text is selected when the control gains focus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
editControl:SetSelectAllOnFocus(true)
