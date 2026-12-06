+++
title = "IsInLFGGroup"
api_version = "101051"
category = "Group & Instance"
+++

# IsInLFGGroup

Checks if the player is currently in a Looking For Group (LFG) group.

## Signature

```lua
IsInLFGGroup()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInLFGGroup | bool | Returns `true` if the player is in an LFG group, otherwise `false`. |

## Example

```lua
if IsInLFGGroup() then
    print("You are in an LFG group.")
else
    print("You are not in an LFG group.")
end
