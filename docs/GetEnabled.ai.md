+++
title = "GetEnabled"
api_version = "101051"
category = "General"
+++

# GetEnabled

Checks whether a control is enabled.

## Signature

```lua
GetEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | True if the control is enabled, false otherwise. |

## Example

```lua
if control:GetEnabled() then
    control:Activate()
end
