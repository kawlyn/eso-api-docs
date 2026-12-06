+++
title = "IsJusticeEnabled"
api_version = "101051"
category = "General"
+++

# IsJusticeEnabled

Checks whether the justice system is enabled to determine visibility of bounty display elements.

## Signature

```lua
IsJusticeEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isJusticeEnabled | bool | Returns `true` if the justice system is enabled, otherwise `false`. |

## Example

```lua
if IsJusticeEnabled() then
    self.control:SetHidden(false)
else
    self.control:SetHidden(true)
end
