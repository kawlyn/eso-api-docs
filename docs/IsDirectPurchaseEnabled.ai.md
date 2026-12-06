+++
title = "IsDirectPurchaseEnabled"
api_version = "101051"
category = "General"
+++

# IsDirectPurchaseEnabled

Checks whether the direct purchase system is enabled.

## Signature

```lua
IsDirectPurchaseEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | True if the system is enabled, otherwise false. |

## Example

```lua
if IsDirectPurchaseEnabled() then
    -- System is enabled
end
