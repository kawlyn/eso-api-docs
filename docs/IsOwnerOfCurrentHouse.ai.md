+++
title = "IsOwnerOfCurrentHouse"
api_version = "101051"
category = "General"
+++

# IsOwnerOfCurrentHouse

Checks whether the player owns the house they are currently in.

## Signature

```lua
IsOwnerOfCurrentHouse()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOwner | bool | True if the player owns the current house, false otherwise. |

## Example

```lua
if IsOwnerOfCurrentHouse() then
    print("You own this house")
end
