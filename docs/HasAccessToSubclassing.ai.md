+++
title = "HasAccessToSubclassing"
api_version = "101051"
category = "General"
+++

# HasAccessToSubclassing

Checks whether the player has access to subclassing.

## Signature

```lua
HasAccessToSubclassing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAccess | bool | `true` if the player has access to subclassing, `false` otherwise. |

## Example

```lua
if HasAccessToSubclassing() then
    -- Logic to show subclassing options
else
    -- Logic to hide options or show requirements
end
