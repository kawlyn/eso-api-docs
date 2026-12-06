+++
title = "IsEnabled"
api_version = "101051"
category = "General"
+++

# IsEnabled

Checks whether the object is currently enabled.

## Signature

```lua
IsEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | True if the object is enabled, otherwise false. |

## Example

```lua
if self:IsEnabled() then
    if selected then
        return self.selectedNameColor
    else
        return self.unselectedNameColor
    end
end
