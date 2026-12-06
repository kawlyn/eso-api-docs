+++
title = "IsMounted"
api_version = "101051"
category = "General"
+++

# IsMounted

Checks whether the player is currently mounted.

## Signature

```lua
IsMounted()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mounted | bool | True if the player is mounted, otherwise false. |

## Example

```lua
if not IsMounted() then
    return
end
