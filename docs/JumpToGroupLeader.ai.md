+++
title = "JumpToGroupLeader"
api_version = "101051"
category = "Group & Instance"
+++

# JumpToGroupLeader

Teleports the player to the location of the group leader.

## Signature

```lua
JumpToGroupLeader()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SLASH_COMMANDS[GetString(SI_SLASH_JUMP_TO_LEADER)] = function(txt)
    JumpToGroupLeader(txt)
end
