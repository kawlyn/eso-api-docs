+++
title = "ClearAllSurfaces"
api_version = "101051"
category = "General"
+++

# ClearAllSurfaces

Removes all surfaces from a control.

## Signature

```lua
ClearAllSurfaces()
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
local control = CreateControl("MyControl", GuiRoot, CT_CONTROL)
control:ClearAllSurfaces()
