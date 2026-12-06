+++
title = "GetOwningWindow"
api_version = "101051"
category = "General"
+++

# GetOwningWindow

Returns the top-level window that owns the control.

## Signature

```lua
GetOwningWindow()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| OwningTopLevelWindow | object | The top-level window that owns the control. |

## Example

```lua
local window = control:GetOwningWindow()
