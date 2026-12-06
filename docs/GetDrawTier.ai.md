+++
title = "GetDrawTier"
api_version = "101051"
category = "General"
+++

# GetDrawTier

Retrieves the draw tier of a control.

## Signature

```lua
GetDrawTier()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tier | DrawTier | The draw tier of the control. |

## Example

```lua
local control = GetControl(1, "MyControl")
local tier = control:GetDrawTier()
