+++
title = "HasCraftBagAccess"
api_version = "101051"
category = "General"
+++

# HasCraftBagAccess

Checks if the player has access to the craft bag and returns a boolean indicating the result.

## Signature

```lua
HasCraftBagAccess()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAccess | bool | Indicates whether the player has access to the craft bag. |

## Example

```lua
if HasCraftBagAccess() then
    -- Logic for when access is granted
end
