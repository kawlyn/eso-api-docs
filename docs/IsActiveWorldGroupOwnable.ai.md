+++
title = "IsActiveWorldGroupOwnable"
api_version = "101051"
category = "Group & Instance"
+++

# IsActiveWorldGroupOwnable

Checks if the current world group is an instance that can be disbanded as an instance.

## Signature

```lua
IsActiveWorldGroupOwnable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isWorldGroupOwnable | bool | `true` if the world group is an instance, `false` otherwise. |

## Example

```lua
if IsActiveWorldGroupOwnable() then
    print("Disbanding instance group.")
else
    print("Disbanding regular group.")
end
